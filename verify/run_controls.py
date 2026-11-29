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
    with (m / "core.md").open("a", encoding="utf-8", newline="\n") as f:
        f.write("\nSee `ops/40-maintenance.md` and `../../outside.md`.\n")
    bad = sk.check_cites(m)
    report("K1", "every cited file is a seed file", f"{len(good)} dangling", f"{len(bad)} dangling (2 planted)",
           len(good) == 0 and len(bad) == 2)


def k2(scratch: Path) -> None:
    good = sk.check_machine(sk.SEED)
    m = copy_seed(scratch, "k2")
    with (m / "GROW.md").open("a", encoding="utf-8", newline="\n") as f:
        f.write("\nlook in E:\\data\\x\nand ~/notes\nrun `tools/foo/bar.py`\n")
    bad = sk.check_machine(m)
    report("K2", "no machine path, no cite of tooling", f"{len(good)} hits", f"{len(bad)} hits (3 planted lines)",
           len(good) == 0 and len(bad) == 3)


def k3(scratch: Path) -> None:
    good = sk.check_questions(sk.SEED)
    q = sk.load_questions(sk.SEED)
    asked = [x["id"] for x in q["questions"] if x["mode"] == "ask"]
    caught: dict[str, list[str]] = {}

    def mutate(name: str, fn) -> None:
        m = copy_seed(scratch, "k3-" + name.replace(":", "-"))
        data = json.loads((m / "questions.json").read_text(encoding="utf-8"))
        fn(data, m)
        (m / "questions.json").write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")
        caught[name] = codes(sk.check_questions(m))

    for qid in asked:                                    # derived from the artifact: every asked question
        def drop_default(data, m, qid=qid):
            x = next(z for z in data["questions"] if z["id"] == qid)
            del x["options"][x["default"]]
        mutate(f"default-gone:{qid}", drop_default)

        def unmark(data, m, qid=qid):
            x = next(z for z in data["questions"] if z["id"] == qid)
            lab = x["options"][x["default"]]["label"]
            lab["zh-TW"], lab["en"] = lab["zh-TW"].replace("建議", ""), lab["en"].replace("recommended", "")
        mutate(f"unmarked:{qid}", unmark)

    def one_more(data, m):
        extra = json.loads(json.dumps(next(z for z in data["questions"] if z["mode"] == "ask")))
        extra["id"] = "extra"
        data["questions"].append(extra)
    mutate("one-question-too-many", one_more)

    def stray_slot(data, m):
        with (m / "owner-zone.template.md").open("a", encoding="utf-8", newline="\n") as f:
            f.write("- {{favourite_colour}}\n")
    mutate("slot-without-question", stray_slot)

    missed = [n for n, c in caught.items() if not c]
    report("K3", "a beginner can answer every question (default, marked recommendation, two languages, small batch)",
           f"{len(good)} failures; {len(asked)} asked of max {q['max_asked']}",
           f"{len(caught) - len(missed)} of {len(caught)} planted defects caught", len(good) == 0 and not missed)
    for n in missed:
        print(f"   not caught: {n}")


def k4(scratch: Path) -> None:
    good, line = sk.check_budgets(sk.SEED)
    m = copy_seed(scratch, "k4")
    with (m / "core.md").open("a", encoding="utf-8", newline="\n") as f:
        f.write("x" * (sk.CORE_MAX_BYTES + 1) + "\n")
    bad, bad_line = sk.check_budgets(m)
    report("K4", "size budgets", f"{len(good)} over ({line})", f"{len(bad)} over ({bad_line.split(';')[0]})",
           len(good) == 0 and len(bad) >= 1)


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
    report("K5", "manifest equals the files; version is the change log's top entry",
           f"{len(good)} mismatches, version {top}", f"{named} of {len(files)} one-byte changes named by file",
           len(good) == 0 and named == len(files))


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

    def mutant(name: str, want: str, fn, inline: bool = False) -> tuple[str, bool, list[str]]:
        h = scratch / ("m-" + name)
        shutil.copytree(s3 if inline else s2, h)
        fn(h)
        got = codes(sk.check_install(h, before={}, before_instruction=None) if inline
                    else sk.check_install(h, before=snap, before_instruction=prev))
        return name, want in got, got

    def sub(h: Path, a: str, b: str) -> None:
        p = h / "CLAUDE.md"
        t = p.read_text(encoding="utf-8")
        assert a in t, a
        p.write_text(t.replace(a, b, 1), encoding="utf-8", newline="\n")

    block = sk.BEGIN + " (x) -->\n" + sk.IMPORT_LINE + "\n" + sk.END + "\n"
    rows = [
        mutant("slot-left", "slot-left", lambda h: sub(h, "I know my tools.", "{{explain_level}} I know my tools.")),
        mutant("two-blocks", "managed-block", lambda h: (h / "CLAUDE.md").open("a", encoding="utf-8", newline="\n").write(block)),
        mutant("seed-file-edited", "seed-file-changed",
               lambda h: (h / sk.FOLDER / "core.md").open("a", encoding="utf-8", newline="\n").write("- my own rule\n")),
        mutant("record-missing", "record-missing", lambda h: (h / sk.FOLDER / sk.RECORD).unlink()),
        mutant("settings-touched", "touched-existing", lambda h: (h / "settings.json").write_text('{"theme": "light"}\n', encoding="utf-8")),
        mutant("old-rules-rewritten", "prefix-changed", lambda h: sub(h, "- Always answer in English.", "- Always answer in French.")),
        mutant("import-target-gone", "seed-file-missing", lambda h: (h / sk.FOLDER / "core.md").unlink()),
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
        for k in (k1, k2, k3, k4, k5, k6, k7):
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
