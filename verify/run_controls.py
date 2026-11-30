"""Two-sided acceptance controls for the seed. Standard library only (Python 3.10+).

    python -X utf8 verify/run_controls.py <a-new-empty-dir>

Each control runs the real check on the shipped seed (must pass) and on a copy with one planted
defect (must fail), and prints both asserted values, not just the verdict. The scratch folder
must not exist or must be empty; the controls copy `seed/` there, mutate the copies and remove
them. Nothing outside the scratch folder is written, and no installed config home is read.

Evidence rung: example scenarios with known-bad mutants (rung 0 of a verification ladder);
K3 and K5 derive their mutants from the artifact (every asked question, every seed file).
Exit: 0 every control ok, 1 a control failed, 2 could not run. A line ending `-> UNDT` is a
control that could not be decided on this machine (it is not a pass).
"""
from __future__ import annotations

import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import seedkit as sk  # noqa: E402

results: list[tuple[str, str]] = []


def report(kid: str, title: str, good: object, bad: object, ok: bool | None) -> None:
    verdict = "UNDT" if ok is None else ("ok" if ok else "FAILED")
    results.append((kid, verdict))
    print(f"{kid} {title}: good={good} | planted={bad} -> {verdict}")


def copy_seed(scratch: Path, name: str) -> Path:
    dst = scratch / name
    shutil.copytree(sk.SEED, dst)
    return dst


def codes(fails: list[str]) -> list[str]:
    return sorted({f.split()[1] for f in fails})


def k1(scratch: Path) -> None:
    good = sk.check_cites(sk.SEED)
    m = copy_seed(scratch, "k1")
    planted = ["`ops/40-maintenance.md`", "`../../outside.md`", "[the old notes](notes/old.md)",
               "`ops/99-gone.md#R3`", "[a rule](ops/98-gone.md#R2)"]
    with (m / "core.md").open("a", encoding="utf-8", newline="\n") as f:
        f.write("\nSee " + ", ".join(planted) + ".\n")
    bad = sk.check_cites(m)
    report("K1", "every cited file is a seed file (backticked name or Markdown link; the file, not the #anchor)", f"{len(good)} dangling",
           f"{len(bad)} dangling ({len(planted)} planted)", len(good) == 0 and len(bad) == len(planted))


def k2(scratch: Path) -> None:
    good = sk.check_machine(sk.SEED)
    m = copy_seed(scratch, "k2")
    planted = ["look in E:\\data\\x", "and ~/notes", "run `tools/foo/bar.py`", "set NOTES=~/notes", "see [~/notes]",
               "under $HOME/notes", "under %USERPROFILE%\\notes", "under $env:USERPROFILE\\notes", "under /mnt/c/notes",
               "cd /mnt/c and look", "under $USERPROFILE/notes", "under %HOME%\\notes"]
    with (m / "GROW.md").open("a", encoding="utf-8", newline="\n") as f:
        f.write("\n" + "\n".join(planted) + "\n")
    bad = sk.check_machine(m)
    report("K2", "no machine path, no cite of tooling", f"{len(good)} hits",
           f"{len(bad)} hits ({len(planted)} planted lines)", len(good) == 0 and len(bad) == len(planted))


def k3(scratch: Path) -> None:
    good = sk.check_questions(sk.SEED)
    q = sk.load_questions(sk.SEED)
    asked = [x["id"] for x in q["questions"] if x["mode"] == "ask"]
    caught: dict[str, tuple[str, list[str]]] = {}

    def mutate(name: str, want: str, fn) -> None:
        m = copy_seed(scratch, "k3-" + name.replace(":", "-"))
        data = json.loads((m / "questions.json").read_text(encoding="utf-8"))
        fn(data, m)
        (m / "questions.json").write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")
        caught[name] = (want, codes(sk.check_questions(m)))

    def relabel(data, qid, option, zh, en):
        lab = next(z for z in data["questions"] if z["id"] == qid)["options"][option]["label"]
        lab["zh-TW"], lab["en"] = zh(lab["zh-TW"]), en(lab["en"])

    for qid in asked:                                    # derived from the artifact: every asked question
        x0 = next(z for z in q["questions"] if z["id"] == qid)
        other = next(o for o in x0["options"] if o != x0["default"])

        def drop_default(data, m, qid=qid):
            x = next(z for z in data["questions"] if z["id"] == qid)
            del x["options"][x["default"]]
        mutate(f"default-gone:{qid}", "question-default", drop_default)
        mutate(f"unmarked:{qid}", "question-recommended", lambda d, m, qid=qid, o=x0["default"]: relabel(
            d, qid, o, lambda s: s.replace(sk.REC_MARK["zh-TW"], ""), lambda s: s.replace(sk.REC_MARK["en"], "")))
        mutate(f"negated-mark:{qid}", "question-recommended", lambda d, m, qid=qid, o=x0["default"]: relabel(
            d, qid, o, lambda s: s.replace("（建議）", "（不建議）"), lambda s: s.replace("(recommended)", "(not recommended)")))
        mutate(f"second-marked:{qid}", "question-recommended", lambda d, m, qid=qid, o=other: relabel(
            d, qid, o, lambda s: s + sk.REC_MARK["zh-TW"], lambda s: s + " " + sk.REC_MARK["en"]))

    def one_more(data, m):
        # a well-formed extra asked question WITH its slot, so only the count limit can catch it
        extra = json.loads(json.dumps(next(z for z in data["questions"] if z["mode"] == "ask")))
        extra["id"] = "extra"
        data["questions"].append(extra)
        with (m / "owner-zone.template.md").open("a", encoding="utf-8", newline="\n") as f:
            f.write("- {{extra}}\n")
    mutate("one-question-too-many", "question-count", one_more)

    def stray_slot(data, m):
        with (m / "owner-zone.template.md").open("a", encoding="utf-8", newline="\n") as f:
            f.write("- {{favourite_colour}}\n")
    mutate("slot-without-question", "slot-unknown", stray_slot)

    # one mutant per remaining question check, on the first asked and the first probe question
    def qx(data, mode):
        return next(z for z in data["questions"] if z["mode"] == mode)

    def dup_id(data, m):
        data["questions"].append(json.loads(json.dumps(qx(data, "probe"))))
    mutate("id-twice", "question-id", dup_id)
    mutate("mode-unknown", "question-mode", lambda d, m: qx(d, "ask").__setitem__("mode", "maybe"))
    mutate("probe-text-gone", "question-probe", lambda d, m: qx(d, "probe").pop("probe"))
    mutate("changes-gone", "question-changes", lambda d, m: qx(d, "ask").pop("changes"))
    for lang in ("zh-TW", "en"):
        mutate(f"wording-gone:{lang}", "question-wording", lambda d, m, lang=lang: qx(d, "ask")["ask"].pop(lang))
        mutate(f"label-gone:{lang}", "question-wording",
               lambda d, m, lang=lang: next(iter(qx(d, "ask")["options"].values()))["label"].pop(lang))
    mutate("line-with-slot", "question-line",
           lambda d, m: next(iter(qx(d, "ask")["options"].values())).__setitem__("line", "- {{oops}}"))
    mutate("default-key-gone", "question-default", lambda d, m: qx(d, "ask").pop("default"))

    def one_option(data, m):
        x = next(z for z in data["questions"] if z["mode"] == "ask" and len(z["options"]) > 2)
        x["options"] = {x["default"]: x["options"][x["default"]]}
    mutate("one-option-left", "question-options", one_option)
    mutate("free-text-line-without-value", "question-line",
           lambda d, m: next(z for z in d["questions"] if not z.get("options")).__setitem__("line", "- fixed"))

    def slot_twice(data, m):
        with (m / "owner-zone.template.md").open("a", encoding="utf-8", newline="\n") as f:
            f.write("- {{%s}}\n" % qx(data, "ask")["id"])
    mutate("slot-twice", "slot-count", slot_twice)

    # each planted defect must be caught by ITS OWN code; the count limit by nothing else (removing it must turn red)
    missed = [n for n, (want, got) in caught.items()
              if want not in got or (n == "one-question-too-many" and got != [want])]
    report("K3", "a beginner can answer every question (default, marked recommendation, two languages, small batch)",
           f"{len(good)} failures; {len(asked)} asked of max {q['max_asked']}",
           f"{len(caught) - len(missed)} of {len(caught)} planted defects caught", len(good) == 0 and not missed)
    for n in missed:
        print(f"   not caught by its own code alone: {n} (want {caught[n][0]}, codes seen: {caught[n][1]})")


def k4(scratch: Path) -> None:
    good, line = sk.check_budgets(sk.SEED)
    core = (sk.SEED / "core.md").read_bytes()
    total = sum(len(b) for b in sk.seed_files(sk.SEED).values())

    def grow(name: str, rel: str, data: bytes) -> list[str]:
        m = copy_seed(scratch, "k4-" + name)
        with (m / rel).open("ab") as f:
            f.write(data)
        return codes(sk.check_budgets(m)[0])

    # magnitudes come from the shipped seed: each mutant crosses exactly one limit
    rows = [
        ("core-bytes", "budget-core-bytes", grow("core-bytes", "core.md", b"x" * (sk.CORE_MAX_BYTES - len(core) + 1))),
        ("core-lines", "budget-core-lines", grow("core-lines", "core.md", b"\n" * (sk.CORE_MAX_LINES - core.count(b"\n") + 1))),
        ("one-ops-file", "budget-ops", grow("one-ops-file", "ops/OPS.md",
                                            b"x" * (sk.OPS_MAX_BYTES - len((sk.SEED / "ops/OPS.md").read_bytes()) + 1))),
        ("seed-total", "budget-total", grow("seed-total", "PHILOSOPHY.md", b"x" * (sk.SEED_MAX_BYTES - total + 1))),
    ]
    missed = [(n, got) for n, want, got in rows if got != [want]]
    report("K4", "size budgets (core bytes, core lines, each ops file, seed total)", f"{len(good)} over ({line})",
           f"{len(rows) - len(missed)} of {len(rows)} limits caught alone by their own code", len(good) == 0 and not missed)
    for n, got in missed:
        print(f"   not caught alone: {n} (codes seen: {got})")


def k5(scratch: Path) -> None:
    good = sk.check_manifest(sk.SEED, sk.REPO)
    files = sorted(json.loads((sk.SEED / sk.MANIFEST).read_text(encoding="utf-8"))["files"])
    named = 0
    for i, rel in enumerate(files):                      # derived from the artifact: every seed file
        m = copy_seed(scratch, f"k5-{i}")
        p = m / rel
        b = bytearray(p.read_bytes())
        b[0] ^= 0x01
        p.write_bytes(bytes(b))
        named += sk.check_manifest(m, None) == [f"FAIL manifest-mismatch {rel}"]
    top = sk.changelog_version(sk.REPO)
    # the version side: a change log whose top entry is another version
    fake = scratch / "k5-repo"
    fake.mkdir()
    (fake / "CHANGELOG.md").write_text("# Changelog\n\n## v9.9.9 - 2000-01-01\n", encoding="utf-8")
    ver = codes(sk.check_manifest(sk.SEED, fake))
    gone = copy_seed(scratch, "k5-no-manifest")
    (gone / sk.MANIFEST).unlink()
    missing = codes(sk.check_manifest(gone, None))
    report("K5", "manifest equals the files; version is the change log's top entry",
           f"{len(good)} mismatches, version {top}",
           f"{named} of {len(files)} one-byte changes named by file; change log at 9.9.9 -> {ver}; manifest removed -> {missing}",
           len(good) == 0 and named == len(files) and ver == ["manifest-version"] and missing == ["manifest-missing"])


def k6(scratch: Path) -> None:
    # S1 empty home, every default
    s1 = scratch / "home-empty"
    sk.reference_install(sk.SEED, s1, date="2000-01-01")
    f1 = sk.check_install(s1, before={}, before_instruction=None)
    # S2 a home that already has rules, settings and a rules folder; the owner already ruled on language
    s2 = scratch / "home-existing"
    (s2 / "rules").mkdir(parents=True)
    old = "# My rules\n\n- Always answer in English.\n- Never touch the folder Archive2019.\n- In a template keep {{name}} as written.\n"
    (s2 / "CLAUDE.md").write_text(old, encoding="utf-8", newline="\n")
    (s2 / "settings.json").write_text('{"theme": "dark"}\n', encoding="utf-8")
    (s2 / "rules" / "mine.md").write_text("# mine\n", encoding="utf-8")
    snap, prev = sk.snapshot(s2), (s2 / "CLAUDE.md").read_bytes()
    sk.reference_install(sk.SEED, s2, answers={"explain_level": "fluent", "git": "present"}, left_out=["reply_language"],
                         date="2000-01-01", conflicts=[{"topic": "reply language", "owner_line": "- Always answer in English.",
                                                        "resolution": "kept the owner's line"}])
    f2 = sk.check_install(s2, before=snap, before_instruction=prev)
    kept = "Reply to me in" not in (s2 / "CLAUDE.md").read_text(encoding="utf-8")
    # S3 inline mode (an agent with no import support)
    s3 = scratch / "home-inline"
    sk.reference_install(sk.SEED, s3, mode="inline", date="2000-01-01")
    f3 = sk.check_install(s3, before={}, before_instruction=None)
    # the inline opening line has its home in the seed text; the checker's constant must be that sentence
    note_in_seed = sk.INLINE_NOTE in (sk.SEED / "SETUP-AND-UPGRADE.md").read_text(encoding="utf-8")
    good_ok = not f1 and not f2 and not f3 and kept and note_in_seed

    def mutant(name: str, want: str | tuple[str, ...], fn, inline: bool = False,
               no_prev: bool = False) -> tuple[str, bool, list[str]]:
        h = scratch / ("m-" + name)
        shutil.copytree(s3 if inline else s2, h)
        fn(h)
        got = codes(sk.check_install(h, before={}, before_instruction=None) if inline
                    else sk.check_install(h, before=snap, before_instruction=None if no_prev else prev))
        return name, all(w in got for w in ((want,) if isinstance(want, str) else want)), got

    def sub(h: Path, a: str, b: str) -> None:
        p = h / "CLAUDE.md"
        t = p.read_text(encoding="utf-8")
        assert a in t, a
        p.write_text(t.replace(a, b, 1), encoding="utf-8", newline="\n")

    def rec(h: Path, fn) -> None:
        p = h / sk.FOLDER / sk.RECORD
        r = json.loads(p.read_text(encoding="utf-8"))
        fn(r)
        p.write_text(json.dumps(r, ensure_ascii=False), encoding="utf-8")

    block = sk.BEGIN + " (x) -->\n" + sk.IMPORT_LINE + "\n" + sk.END + "\n"
    rows = [
        mutant("record-not-json", "record-unreadable", lambda h: (h / sk.FOLDER / sk.RECORD).write_text("{", encoding="utf-8")),
        mutant("record-key-gone", "record-key", lambda h: rec(h, lambda r: r.pop("conflicts"))),
        mutant("record-old-version", "record-version", lambda h: rec(h, lambda r: r.__setitem__("version", "0.0.0"))),
        mutant("record-mode-unknown", "record-mode", lambda h: rec(h, lambda r: r.__setitem__("mode", "copy"))),
        mutant("answer-gone", "answer-missing", lambda h: rec(h, lambda r: r["answers"].pop("git"))),
        mutant("zone-heading-twice", "owner-zone", lambda h: (h / "CLAUDE.md").open("a", encoding="utf-8", newline="\n")
               .write("\n" + sk.ZONE_HEADING + "\n")),
        mutant("old-bytes-not-supplied", "prefix-unchecked", lambda h: None, no_prev=True),
        mutant("inline-text-differs", "managed-block", lambda h: sub(h, sk.END, "- an extra rule\n" + sk.END), inline=True),
        mutant("import-line-changed", "managed-block", lambda h: sub(h, sk.IMPORT_LINE, "@bache-seed/other.md")),
        mutant("manifest-gone", "not-installed", lambda h: (h / sk.FOLDER / sk.MANIFEST).unlink()),
        mutant("instruction-file-gone", "instruction-file-missing", lambda h: (h / sk.INSTRUCTION).unlink()),
        mutant("slot-left", "slot-left", lambda h: sub(h, "I know my tools.", "{{explain_level}} I know my tools.")),
        mutant("two-blocks", "managed-block", lambda h: (h / "CLAUDE.md").open("a", encoding="utf-8", newline="\n").write(block)),
        mutant("seed-file-edited", "seed-file-changed",
               lambda h: (h / sk.FOLDER / "core.md").open("a", encoding="utf-8", newline="\n").write("- my own rule\n")),
        mutant("record-missing", "record-missing", lambda h: (h / sk.FOLDER / sk.RECORD).unlink()),
        mutant("settings-touched", "touched-existing", lambda h: (h / "settings.json").write_text('{"theme": "light"}\n', encoding="utf-8")),
        mutant("old-rules-rewritten", "prefix-changed", lambda h: sub(h, "- Always answer in English.", "- Always answer in French.")),
        mutant("import-target-gone", ("seed-file-missing", "import-target"), lambda h: (h / sk.FOLDER / "core.md").unlink()),
        mutant("answer-not-an-option", "answer-not-an-option",
               lambda h: (h / sk.FOLDER / sk.RECORD).write_text(
                   (h / sk.FOLDER / sk.RECORD).read_text(encoding="utf-8").replace('"autonomy": "balanced"', '"autonomy": "whatever"'),
                   encoding="utf-8")),
        mutant("preference-line-gone", "preference-line", lambda h: sub(h, "I know my tools.", "I know some tools.")),
        mutant("stray-file-in-home", "wrote-outside", lambda h: (h / "notes.txt").write_text("x", encoding="utf-8")),
        mutant("inline-note-gone", "inline-note", lambda h: sub(h, sk.INLINE_NOTE + "\n", ""), inline=True),
    ]
    missed = [(n, got) for n, hit, got in rows if not hit]
    report("K6", "install check: empty home, home with existing rules (owner's language line kept), inline mode",
           f"{len(f1)}+{len(f2)}+{len(f3)} failures, owner's line kept={kept}, inline opening line is the seed's sentence={note_in_seed}",
           f"{len(rows) - len(missed)} of {len(rows)} planted defects caught by their own code", good_ok and not missed)
    for line in f1 + f2 + f3:
        print("   " + line)
    for n, got in missed:
        print(f"   not caught: {n} (codes seen: {got})")


def k7(scratch: Path) -> None:
    """A seed tree containing a junction or symlink is refused by name; the outside file is not shipped."""
    m = copy_seed(scratch, "k7")
    outside = scratch / "k7-outside"
    outside.mkdir()
    (outside / "secret.md").write_text("not part of the seed\n", encoding="utf-8")
    link = m / "linked"
    try:
        if os.name == "nt":
            r = subprocess.run(["cmd", "/c", "mklink", "/J", str(link), str(outside)], capture_output=True, text=True)
            if r.returncode != 0:
                raise OSError(r.stderr.strip() or r.stdout.strip())
        else:
            os.symlink(outside, link, target_is_directory=True)
    except OSError as e:
        report("K7", "a linked folder inside the seed is refused", "n/a", f"could not create a link here ({e})", None)
        return
    try:
        sk.make_manifest(m, "0.0.0")
        refused, named = False, ""
    except sk.Refuse as e:
        refused, named = True, str(e)
    loose = [p.relative_to(m).as_posix() for p in sk.walk_files(m, strict=False)]
    try:
        clean = sk.make_manifest(sk.SEED, "0.0.0")
        clean_ok = "linked/secret.md" not in clean["files"]
    except sk.Refuse:
        clean_ok = False
    if os.name == "nt":
        subprocess.run(["cmd", "/c", "rmdir", str(link)], capture_output=True)
    else:
        link.unlink()
    report("K7", "a linked folder inside the seed is refused by name, never walked into",
           f"shipped seed walks clean={clean_ok}", f"refused={refused}, link named={'linked' in named}, outside file listed by the lenient walk={'linked/secret.md' in loose}",
           clean_ok and refused and "linked" in named and "linked/secret.md" not in loose and (outside / "secret.md").is_file())


def undo_as_written(h: Path, full: bool = False) -> None:
    """SETUP Part A8 done literally: delete the seed folder, then remove the lines from the begin marker to
    the end marker, both included; with full=True the owner zone goes too (a full removal)."""
    shutil.rmtree(h / sk.FOLDER)
    p = h / sk.INSTRUCTION
    lines = p.read_text(encoding="utf-8").split("\n")
    b = next(i for i, x in enumerate(lines) if x.startswith(sk.BEGIN))
    e = next(i for i, x in enumerate(lines) if x == sk.END)
    del lines[b:e + 1]
    if full:
        z = next(i for i, x in enumerate(lines) if x == sk.ZONE_HEADING)
        del lines[z:]
    text = "\n".join(lines).rstrip("\n")
    p.write_text(text + "\n" if text else "", encoding="utf-8", newline="\n")


def k8(scratch: Path) -> None:
    """A8: the two undo actions leave every earlier file as it was and the instruction file as its old bytes
    plus, at most, the owner zone."""
    def home_with_rules(name: str) -> tuple[Path, dict, bytes]:
        h = scratch / name
        (h / "rules").mkdir(parents=True)
        (h / "CLAUDE.md").write_text("# My rules\n\n- Never touch the folder Archive2019.\n", encoding="utf-8", newline="\n")
        (h / "settings.json").write_text('{"theme": "dark"}\n', encoding="utf-8")
        (h / "rules" / "mine.md").write_text("# mine\n", encoding="utf-8")
        snap, prev = sk.snapshot(h), (h / "CLAUDE.md").read_bytes()
        sk.reference_install(sk.SEED, h, date="2000-01-01")
        return h, snap, prev

    good = {}
    for name, full in (("keep-zone", False), ("full", True)):
        h, snap, prev = home_with_rules("u-" + name)
        undo_as_written(h, full)
        good[name] = sk.check_undo(h, snap, prev)
    e = scratch / "u-empty"                                # an instruction file the install itself created
    sk.reference_install(sk.SEED, e, date="2000-01-01")
    undo_as_written(e)
    good["empty-home"] = sk.check_undo(e, {}, None)
    i = scratch / "u-inline"                               # inline mode: core.md's text sits inside the block
    sk.reference_install(sk.SEED, i, mode="inline", date="2000-01-01")
    undo_as_written(i)
    good["inline"] = sk.check_undo(i, {}, None)

    def mutant(name: str, want: str, fn, inline: bool = False) -> tuple[str, bool, list[str]]:
        if inline:
            h, snap, prev = scratch / ("um-" + name), {}, None
            sk.reference_install(sk.SEED, h, mode="inline", date="2000-01-01")
        else:
            h, snap, prev = home_with_rules("um-" + name)
        undo_as_written(h)
        fn(h)
        got = codes(sk.check_undo(h, snap, prev))
        return name, want in got, got

    def text_sub(h: Path, a: str, b: str) -> None:
        p = h / sk.INSTRUCTION
        p.write_text(p.read_text(encoding="utf-8").replace(a, b, 1), encoding="utf-8", newline="\n")

    rows = [
        mutant("folder-left", "undo-folder-left", lambda h: sk.reference_install(sk.SEED, scratch / "um-src", date="2000-01-01")
               or shutil.copytree(scratch / "um-src" / sk.FOLDER, h / sk.FOLDER)),
        mutant("only-import-line-removed", "undo-block-left", lambda h: (h / sk.INSTRUCTION).open("a", encoding="utf-8", newline="\n")
               .write(sk.BEGIN + " (x) -->\n" + sk.END + "\n")),
        mutant("settings-touched", "touched-existing", lambda h: (h / "settings.json").write_text("{}\n", encoding="utf-8")),
        mutant("old-rules-rewritten", "prefix-changed", lambda h: text_sub(h, "Archive2019", "Archive2020")),
        mutant("stray-file-left", "wrote-outside", lambda h: (h / "install-notes.txt").write_text("x", encoding="utf-8")),
        mutant("other-text-left", "undo-extra", lambda h: (h / sk.INSTRUCTION).open("a", encoding="utf-8", newline="\n")
               .write("\n## Something else\n")),
        mutant("text-before-zone", "undo-extra", lambda h: text_sub(h, sk.ZONE_HEADING, "- a stray line\n\n" + sk.ZONE_HEADING)),
        mutant("bare-import-line-left", "undo-block-left", lambda h: (h / sk.INSTRUCTION).open("a", encoding="utf-8", newline="\n")
               .write(sk.IMPORT_LINE + "\n")),
        mutant("inline-text-left", "undo-extra", lambda h: (h / sk.INSTRUCTION).open("a", encoding="utf-8", newline="\n")
               .write((sk.SEED / "core.md").read_text(encoding="utf-8")), inline=True),
    ]
    missed = [(n, got) for n, hit, got in rows if not hit]
    report("K8", "undo as SETUP A8 writes it: home with rules (owner zone kept, and full removal), empty home",
           " + ".join(f"{k} {len(v)} failures" for k, v in good.items()),
           f"{len(rows) - len(missed)} of {len(rows)} planted defects caught by their own code",
           not any(good.values()) and not missed)
    for line in (x for v in good.values() for x in v):
        print("   " + line)
    for n, got in missed:
        print(f"   not caught: {n} (codes seen: {got})")


def main() -> int:
    if len(sys.argv) != 2:
        print(__doc__)
        return 2
    scratch = Path(sys.argv[1]).resolve()
    repo = sk.REPO.resolve()
    if scratch == repo or repo in scratch.parents or scratch in repo.parents:
        print("could not run: the scratch folder must not overlap the repository")
        return 2
    if scratch.exists() and any(scratch.iterdir()):
        print("could not run: the scratch folder must not exist or must be empty")
        return 2
    scratch.mkdir(parents=True, exist_ok=True)
    print(f"python {sys.version.split()[0]} on {sys.platform}; seed version {sk.changelog_version(sk.REPO)}")
    try:
        for k in (k1, k2, k3, k4, k5, k6, k7, k8):
            k(scratch)
    finally:
        shutil.rmtree(scratch, ignore_errors=True)
    ok = sum(v == "ok" for _, v in results)
    undt = sum(v == "UNDT" for _, v in results)
    failed = [k for k, v in results if v == "FAILED"]
    print(f"controls: {ok} of {len(results)} ok, {undt} undetermined, {len(failed)} failed {failed if failed else ''}".rstrip())
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
