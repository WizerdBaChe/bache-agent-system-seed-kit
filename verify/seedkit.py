"""Checks for the seed and for an installed copy of it. Standard library only (Python 3.10+).

    python -X utf8 verify/seedkit.py manifest --version X.Y.Z   write seed/SEED-MANIFEST.json
    python -X utf8 verify/seedkit.py check-seed                 the seed's own properties (K1-K5)
    python -X utf8 verify/seedkit.py snapshot <config-home> <out.json>
    python -X utf8 verify/seedkit.py check-install <config-home> [--before <snapshot.json>]
    python -X utf8 verify/seedkit.py check-undo <config-home> --before <snapshot.json>   (taken before the install)
    python -X utf8 verify/seedkit.py reference-install <config-home> [--mode import|inline]
                                     [--answer id=value]... [--left-out id]... [--date YYYY-MM-DD]

Installing the seed needs none of this: an agent follows seed/SETUP-AND-UPGRADE.md by hand.
`reference-install` is the same procedure (Part B steps 6-7) written as code so that the
controls have a known-good install to mutate; `check-install` is Part B step 8 plus the
properties of Part A that can be read off a finished install.

Exit: 0 pass, 1 a check failed (one `FAIL <code> <detail>` line each), 2 could not run.
"""
from __future__ import annotations

import argparse
import datetime
import hashlib
import json
import os
import re
import shutil
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
SEED = REPO / "seed"
KIT = "bache-agent-system-seed-kit"
FOLDER = "bache-seed"
MANIFEST = "SEED-MANIFEST.json"
RECORD = "install-record.json"
INSTRUCTION = "CLAUDE.md"
BEGIN = "<!-- bache-seed:begin"
END = "<!-- bache-seed:end -->"
ZONE_HEADING = "## My working preferences"
IMPORT_LINE = f"@{FOLDER}/core.md"
SLOT = re.compile(r"\{\{(\w+)\}\}")

# budgets (bytes / lines); ops/00-maintenance-core.md rule 5 states the core.md pair
CORE_MAX_BYTES, CORE_MAX_LINES = 8192, 200
OPS_MAX_BYTES = 8192
SEED_MAX_BYTES = 65536

# names a seed file may cite that are not seed files: the owner's instruction file and the
# record the install writes
CITE_NOT_SEED = {"CLAUDE.md", RECORD}
# a cite is a .md/.json name in backticks or the target of a Markdown link, with an optional #anchor
CITES = [
    re.compile(r"`@?((?:\.\./)*[\w./-]*[\w-]+\.(?:md|json))(?:#[\w.-]*)?`"),
    re.compile(r"\]\(((?:\.\./)*[\w./-]*[\w-]+\.(?:md|json))(?:#[\w.-]*)?\)"),
]
MACHINE = [
    ("drive-path", re.compile(r"\b[A-Za-z]:[\\/]")),
    # ~ followed by a slash, after anything that is not a word character (=~/x, [~/x], (~/x), `~/x`)
    ("home-path", re.compile(r"(?:^|[^\w~])~[\\/]|/home/\w+|/Users/\w+|\\Users\\\w+|/mnt/[a-z](?![\w-])")),
    ("env-path", re.compile(r"\$(?:HOME|USERPROFILE)\b|\$\{(?:HOME|USERPROFILE)\}"
                            r"|\$env:(?:USERPROFILE|HOME|APPDATA|LOCALAPPDATA)\b"
                            r"|%(?:USERPROFILE|HOME|HOMEPATH|APPDATA|LOCALAPPDATA)%", re.I)),
    ("tooling-path", re.compile(r"`(?:tools|hooks|skills|rules|scripts)/[\w./-]+`")),
]
# the default option's label ends with exactly this mark; "（不建議）" / "(not recommended)" is not it
REC_MARK = {"zh-TW": "（建議）", "en": "(recommended)"}
RECORD_KEYS = ("kit", "version", "installed", "config_home", "resolved_by", "mode", "instruction_file",
               "instruction_file_existed", "answers", "answered_by", "left_out", "conflicts", "files",
               "owner_modified", "uninstall")


class Refuse(Exception):
    """The walk met a reparse point (junction or symlink) in a tree whose files get copied."""


def is_reparse(p: Path) -> bool:
    try:
        st = os.lstat(p)
    except OSError:
        return False
    return p.is_symlink() or bool(getattr(st, "st_file_attributes", 0) & 0x400)


def walk_files(root: Path, strict: bool) -> list[Path]:
    """Files under root, never entering a junction or symlink. strict: refuse and name the link
    (the files will be copied or shipped); otherwise skip it (a read-only scan)."""
    out: list[Path] = []
    stack = [root]
    while stack:
        d = stack.pop()
        for e in sorted(d.iterdir(), key=lambda x: x.name):
            if is_reparse(e):
                if strict:
                    raise Refuse(f"reparse-point {e} -> {os.path.realpath(e)}")
                continue
            if e.is_dir():
                stack.append(e)
            elif e.is_file():
                out.append(e)
    return sorted(out)


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def seed_files(seed: Path) -> dict[str, bytes]:
    return {p.relative_to(seed).as_posix(): p.read_bytes() for p in walk_files(seed, strict=True)
            if p.name != MANIFEST}


def make_manifest(seed: Path, version: str) -> dict:
    return {"kit": KIT, "version": version,
            "files": {rel: {"sha256": sha(b), "bytes": len(b)} for rel, b in seed_files(seed).items()}}


# ------------------------------------------------------------------ the seed's own properties

def check_cites(seed: Path) -> list[str]:
    """K1: every file a seed file cites is a seed file (resolved from the citing file's folder)."""
    fails = []
    root = seed.resolve()
    for rel, data in seed_files(seed).items():
        here = (seed / rel).parent
        text = data.decode("utf-8")
        for m in (m for rx in CITES for m in rx.finditer(text)):
            tok = m.group(1)
            if "<" in tok or "*" in tok:
                continue
            if tok.startswith(FOLDER + "/"):
                target = seed / tok[len(FOLDER) + 1:]
            elif tok in CITE_NOT_SEED:
                continue
            else:
                target = here / tok
            target = Path(os.path.normpath(target))
            inside = root == target.resolve() or root in target.resolve().parents
            if not inside or not target.is_file():
                fails.append(f"FAIL dangling-cite {rel}: `{tok}`")
    return fails


def check_machine(seed: Path) -> list[str]:
    """K2: no machine path and no cite of tooling the seed does not carry."""
    fails = []
    for rel, data in seed_files(seed).items():
        for i, line in enumerate(data.decode("utf-8").splitlines(), 1):
            for kind, rx in MACHINE:
                if rx.search(line):
                    fails.append(f"FAIL machine-path {rel}:{i} {kind}")
    return fails


def load_questions(seed: Path) -> dict:
    return json.loads((seed / "questions.json").read_text(encoding="utf-8"))


def check_questions(seed: Path) -> list[str]:
    """K3: every question can be answered by a beginner (a default, a marked recommendation, both
    languages), the batch is small, and the template and the questions name the same slots."""
    fails = []
    q = load_questions(seed)
    ids = [x["id"] for x in q["questions"]]
    if len(ids) != len(set(ids)):
        fails.append("FAIL question-id duplicate")
    asked = [x for x in q["questions"] if x.get("mode") == "ask"]
    if len(asked) > q["max_asked"]:
        fails.append(f"FAIL question-count asked {len(asked)} > max_asked {q['max_asked']}")
    for x in q["questions"]:
        i, mode, opts = x["id"], x.get("mode"), x.get("options")
        if mode not in ("ask", "probe"):
            fails.append(f"FAIL question-mode {i}: {mode!r}")
        if mode == "probe" and not x.get("probe"):
            fails.append(f"FAIL question-probe {i}: no probe text")
        if not x.get("default"):
            fails.append(f"FAIL question-default {i}: none")
        if opts:
            if x.get("default") not in opts:
                fails.append(f"FAIL question-default {i}: {x.get('default')!r} is not an option")
            for name, o in opts.items():
                if not o.get("line") or SLOT.search(o["line"]):
                    fails.append(f"FAIL question-line {i}.{name}")
        elif "{value}" not in x.get("line", ""):
            fails.append(f"FAIL question-line {i}: free-text question needs a line with {{value}}")
        if mode == "ask":
            if not opts or len(opts) < 2:
                fails.append(f"FAIL question-options {i}: an asked question needs at least two options")
            if not x.get("changes"):
                fails.append(f"FAIL question-changes {i}: does not say what the answer changes")
            for lang in ("zh-TW", "en"):
                if not x.get("ask", {}).get(lang):
                    fails.append(f"FAIL question-wording {i}: no {lang} wording")
                for name, o in (opts or {}).items():
                    if not o.get("label", {}).get(lang):
                        fails.append(f"FAIL question-wording {i}.{name}: no {lang} label")
            for name, o in (opts or {}).items():
                lab = o.get("label", {})
                marked = [lang for lang, mark in REC_MARK.items() if lab.get(lang, "").endswith(mark)]
                if name == x.get("default") and len(marked) != len(REC_MARK):
                    fails.append(f"FAIL question-recommended {i}: the default option is not marked as recommended")
                elif name != x.get("default") and marked:
                    fails.append(f"FAIL question-recommended {i}.{name}: an option that is not the default is marked")
    slots = SLOT.findall((seed / "owner-zone.template.md").read_text(encoding="utf-8"))
    for s in slots:
        if s != "install_date" and s not in ids:
            fails.append(f"FAIL slot-unknown {{{{{s}}}}} has no question")
    for i in ids:
        if slots.count(i) != 1:
            fails.append(f"FAIL slot-count question {i} appears {slots.count(i)} time(s) in the template")
    if not fails:
        text = render_zone(seed, default_answers(seed), [], "2000-01-01", "import")
        if SLOT.search(text) or text.count(BEGIN) != 1 or text.count(END) != 1:
            fails.append("FAIL render-default: a slot is left or the managed block is not single")
    return fails


def check_budgets(seed: Path) -> tuple[list[str], str]:
    """K4: the always-loaded file and each on-demand file stay inside their budgets."""
    fails = []
    files = seed_files(seed)
    core = files["core.md"]
    lines = core.count(b"\n")
    if len(core) > CORE_MAX_BYTES:
        fails.append(f"FAIL budget-core-bytes core.md {len(core)} B > {CORE_MAX_BYTES} B")
    if lines > CORE_MAX_LINES:
        fails.append(f"FAIL budget-core-lines core.md {lines} lines > {CORE_MAX_LINES} lines")
    for r, b in sorted(files.items()):
        if r.startswith("ops/") and len(b) > OPS_MAX_BYTES:
            fails.append(f"FAIL budget-ops {r} {len(b)} B > {OPS_MAX_BYTES} B")
    worst = max((len(b), r) for r, b in files.items() if r.startswith("ops/"))
    total = sum(len(b) for b in files.values())
    if total > SEED_MAX_BYTES:
        fails.append(f"FAIL budget-total seed {total} B > {SEED_MAX_BYTES} B")
    return fails, f"core.md {len(core)} B / {lines} lines; largest ops file {worst[0]} B ({worst[1]}); seed total {total} B in {len(files)} files"


def changelog_version(repo: Path) -> str | None:
    f = repo / "CHANGELOG.md"
    if not f.is_file():
        return None
    m = re.search(r"^## v(\d+\.\d+\.\d+)\b", f.read_text(encoding="utf-8"), re.M)
    return m.group(1) if m else None


def check_manifest(seed: Path, repo: Path | None) -> list[str]:
    """K5: the shipped manifest equals the files, and its version is the change log's top entry."""
    f = seed / MANIFEST
    if not f.is_file():
        return [f"FAIL manifest-missing {MANIFEST}"]
    have = json.loads(f.read_text(encoding="utf-8"))
    want = make_manifest(seed, have.get("version", ""))
    fails = []
    for rel in sorted(set(have["files"]) | set(want["files"])):
        if have["files"].get(rel) != want["files"].get(rel):
            fails.append(f"FAIL manifest-mismatch {rel}")
    if repo is not None:
        top = changelog_version(repo)
        if top != have.get("version"):
            fails.append(f"FAIL manifest-version {have.get('version')} != CHANGELOG top {top}")
    return fails


# ------------------------------------------------------------------ install (Part B steps 6-7) and its check (step 8)

def default_answers(seed: Path) -> dict[str, str]:
    return {x["id"]: x["default"] for x in load_questions(seed)["questions"]}


def answer_line(question: dict, value: str) -> str:
    if question.get("options"):
        return question["options"][value]["line"]
    return question["line"].replace("{value}", value)


# Inline mode pastes core.md into the instruction file, where "this folder" would mean the config home:
# the block opens with this line so the files core.md names are still found (SETUP-AND-UPGRADE.md step 6).
INLINE_NOTE = "The files named below are in the `bache-seed` folder beside this file."


def render_zone(seed: Path, answers: dict[str, str], left_out: list[str], date: str, mode: str) -> str:
    qs = {x["id"]: x for x in load_questions(seed)["questions"]}
    out = []
    for line in (seed / "owner-zone.template.md").read_text(encoding="utf-8").splitlines():
        m = SLOT.search(line)
        if m and m.group(1) in qs:
            if m.group(1) in left_out:
                continue
            line = line.replace(m.group(0), answer_line(qs[m.group(1)], answers[m.group(1)]))
        line = line.replace("{{install_date}}", date)
        if line.strip() == IMPORT_LINE and mode == "inline":
            line = INLINE_NOTE + "\n\n" + (seed / "core.md").read_text(encoding="utf-8").rstrip("\n")
        out.append(line)
    return "\n".join(out) + "\n"


def reference_install(seed: Path, home: Path, answers: dict[str, str] | None = None, left_out: list[str] | None = None,
                      mode: str = "import", date: str | None = None, conflicts: list[dict] | None = None) -> None:
    answers = {**default_answers(seed), **(answers or {})}
    left_out = list(left_out or [])
    date = date or datetime.date.today().isoformat()
    dest = home / FOLDER
    if dest.exists():
        raise SystemExit(f"STOP: {dest} exists; that is an upgrade (SETUP-AND-UPGRADE.md Part C), not a first build")
    manifest = json.loads((seed / MANIFEST).read_text(encoding="utf-8"))
    files = seed_files(seed)                       # refuses a reparse point before anything is written
    home.mkdir(parents=True, exist_ok=True)
    for rel in list(manifest["files"]) + [MANIFEST]:
        p = dest / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(seed / rel, p)
    instr = home / INSTRUCTION
    existed = instr.is_file()
    before = instr.read_bytes() if existed else b""
    sep = b"" if not before else (b"\n" if before.endswith(b"\n") else b"\n\n")
    instr.write_bytes(before + sep + render_zone(seed, answers, left_out, date, mode).encode("utf-8"))
    record = {
        "kit": KIT, "version": manifest["version"], "installed": date, "config_home": str(home),
        "resolved_by": "CLAUDE_CONFIG_DIR", "mode": mode, "instruction_file": str(instr),
        "instruction_file_existed": existed, "answers": answers,
        "answered_by": {i: "default" for i in answers}, "left_out": left_out, "conflicts": conflicts or [],
        "files": {rel: sha(b) for rel, b in files.items()}, "owner_modified": [],
        "uninstall": f"delete the folder {FOLDER} and remove the lines from the bache-seed:begin marker to the bache-seed:end marker, both marker lines included",
    }
    (dest / RECORD).write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def snapshot(home: Path) -> dict[str, str]:
    if not home.is_dir():
        return {}
    return {p.relative_to(home).as_posix(): sha(p.read_bytes()) for p in walk_files(home, strict=False)}


def check_install(home: Path, before: dict[str, str] | None = None, before_instruction: bytes | None = None) -> list[str]:
    fails: list[str] = []
    dest = home / FOLDER
    mf = dest / MANIFEST
    if not mf.is_file():
        return [f"FAIL not-installed no {FOLDER}/{MANIFEST} under {home}"]
    manifest = json.loads(mf.read_text(encoding="utf-8"))
    rec_f = dest / RECORD
    record: dict = {}
    if not rec_f.is_file():
        fails.append(f"FAIL record-missing {FOLDER}/{RECORD}")
    else:
        try:
            record = json.loads(rec_f.read_text(encoding="utf-8-sig"))
        except ValueError as e:
            fails.append(f"FAIL record-unreadable {e}")
        for k in RECORD_KEYS:
            if record and k not in record:
                fails.append(f"FAIL record-key {k}")
        if record and record.get("version") != manifest.get("version"):
            fails.append(f"FAIL record-version {record.get('version')} != manifest {manifest.get('version')}")
        if record and record.get("mode") not in ("import", "inline"):
            fails.append(f"FAIL record-mode {record.get('mode')!r}")
    modified = set(record.get("owner_modified") or [])
    for rel, meta in manifest["files"].items():
        p = dest / rel
        if not p.is_file():
            fails.append(f"FAIL seed-file-missing {rel}")
        elif sha(p.read_bytes()) != meta["sha256"] and rel not in modified:
            fails.append(f"FAIL seed-file-changed {rel} (not byte-identical and not recorded as owner_modified)")
    qf = dest / "questions.json"
    qs = {x["id"]: x for x in json.loads(qf.read_text(encoding="utf-8"))["questions"]} if qf.is_file() else {}
    answers, left_out = record.get("answers") or {}, set(record.get("left_out") or [])
    for i, q in qs.items():
        v = answers.get(i)
        if v is None or v == "":
            fails.append(f"FAIL answer-missing {i}")
        elif q.get("options") and v not in q["options"]:
            fails.append(f"FAIL answer-not-an-option {i}={v!r}")
    instr = home / INSTRUCTION
    if not instr.is_file():
        fails.append(f"FAIL instruction-file-missing {INSTRUCTION}")
        return fails
    raw = instr.read_bytes()
    text = raw.decode("utf-8-sig").replace("\r\n", "\n")
    if text.count(BEGIN) != 1 or text.count(END) != 1 or text.find(BEGIN) > text.find(END):
        fails.append(f"FAIL managed-block begin x{text.count(BEGIN)} end x{text.count(END)} (want one of each, in order)")
    else:
        body = text[text.find(BEGIN):text.find(END)].split("\n", 1)[1].strip("\n")
        if record.get("mode") == "inline":
            core = (dest / "core.md").read_text(encoding="utf-8").strip("\n") if (dest / "core.md").is_file() else None
            if not body.startswith(INLINE_NOTE + "\n"):
                fails.append("FAIL inline-note the inline block does not open with the line that says where the seed files are")
            elif body[len(INLINE_NOTE):].strip("\n") != core:
                fails.append("FAIL managed-block inline text differs from core.md")
        elif body != IMPORT_LINE:
            fails.append(f"FAIL managed-block body is not the single line {IMPORT_LINE}")
        elif not (dest / "core.md").is_file():
            fails.append("FAIL import-target missing core.md")
    # a slot is looked for in what the install appended only: the owner's earlier text is the owner's
    left = SLOT.search(text[max(text.rfind(ZONE_HEADING), 0):] if before_instruction is None
                       else raw[len(before_instruction):].decode("utf-8", "replace"))
    if left:
        fails.append(f"FAIL slot-left {left.group(0)}")
    if text.count(ZONE_HEADING) != 1:
        fails.append(f"FAIL owner-zone heading x{text.count(ZONE_HEADING)} (want 1)")
    for i, q in qs.items():
        v = answers.get(i)
        if i in left_out or not v or (q.get("options") and v not in q["options"]):
            continue
        if answer_line(q, v) not in text:
            fails.append(f"FAIL preference-line {i}: the line for {v!r} is not in the instruction file")
    if before is not None:
        now = snapshot(home)
        for rel, h in before.items():
            if rel == INSTRUCTION:
                continue
            if now.get(rel) != h:
                fails.append(f"FAIL touched-existing {rel} ({'removed' if rel not in now else 'changed'})")
        for rel in now:
            if rel not in before and rel != INSTRUCTION and not rel.startswith(FOLDER + "/"):
                fails.append(f"FAIL wrote-outside {rel} (outside {FOLDER}/ and not the instruction file)")
        if INSTRUCTION in before and before_instruction is None:
            fails.append("FAIL prefix-unchecked the instruction file existed before, but its old bytes were not supplied")
    if before_instruction is not None and not raw.startswith(before_instruction):
        fails.append("FAIL prefix-changed the instruction file's earlier content is not an unchanged prefix")
    return fails


def check_undo(home: Path, before: dict[str, str], before_instruction: bytes | None) -> list[str]:
    """SETUP Part A8 read off a home after an undo: the seed folder and the managed block are gone,
    every file that existed before the install is as it was, and the instruction file is its old
    bytes plus, at most, the owner zone (the owner may keep it; removing it too is a full removal)."""
    fails: list[str] = []
    if (home / FOLDER).exists():
        fails.append(f"FAIL undo-folder-left {FOLDER}/ still exists")
    now = snapshot(home)
    for rel, h in before.items():
        if rel != INSTRUCTION and now.get(rel) != h:
            fails.append(f"FAIL touched-existing {rel} ({'removed' if rel not in now else 'changed'})")
    for rel in now:
        if rel not in before and rel != INSTRUCTION:
            fails.append(f"FAIL wrote-outside {rel} (left behind by the install or the undo)")
    instr = home / INSTRUCTION
    raw = instr.read_bytes() if instr.is_file() else b""
    text = raw.decode("utf-8-sig", "replace").replace("\r\n", "\n")
    if BEGIN in text or END in text or IMPORT_LINE in text:
        fails.append("FAIL undo-block-left a bache-seed marker or the import line is still in the instruction file")
    prev = before_instruction or b""
    if not raw.startswith(prev):
        fails.append("FAIL prefix-changed the instruction file's earlier content is not an unchanged prefix")
    else:
        rest = raw[len(prev):].decode("utf-8", "replace").strip("\r\n")
        if rest and not rest.startswith(ZONE_HEADING):
            fails.append("FAIL undo-extra text other than the owner zone was left after the earlier content")
        elif rest.count("\n## ") or rest.count(ZONE_HEADING) > 1:
            fails.append("FAIL undo-extra the kept owner zone is followed by another section")
    return fails


def check_seed(seed: Path, repo: Path | None) -> tuple[list[str], str]:
    budget_fails, budget_line = check_budgets(seed)
    return (check_cites(seed) + check_machine(seed) + check_questions(seed) + budget_fails
            + check_manifest(seed, repo)), budget_line


def main() -> int:
    ap = argparse.ArgumentParser(description=(__doc__ or "").split("\n\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    m = sub.add_parser("manifest"); m.add_argument("--version", required=True)
    sub.add_parser("check-seed")
    s = sub.add_parser("snapshot"); s.add_argument("home"); s.add_argument("out")
    c = sub.add_parser("check-install"); c.add_argument("home"); c.add_argument("--before")
    u = sub.add_parser("check-undo"); u.add_argument("home"); u.add_argument("--before", required=True)
    r = sub.add_parser("reference-install"); r.add_argument("home")
    r.add_argument("--mode", choices=("import", "inline"), default="import")
    r.add_argument("--answer", action="append", default=[]); r.add_argument("--left-out", action="append", default=[])
    r.add_argument("--date")
    a = ap.parse_args()
    try:
        if a.cmd == "manifest":
            data = make_manifest(SEED, a.version)
            (SEED / MANIFEST).write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8", newline="\n")
            print(f"wrote seed/{MANIFEST}: version {a.version}, {len(data['files'])} files")
            return 0
        if a.cmd == "check-seed":
            fails, line = check_seed(SEED, REPO)
            print(line)
        elif a.cmd == "snapshot":
            home = Path(a.home)
            data = {"files": snapshot(home),
                    "instruction_hex": (home / INSTRUCTION).read_bytes().hex() if (home / INSTRUCTION).is_file() else None}
            Path(a.out).write_text(json.dumps(data, indent=1), encoding="utf-8")
            print(f"snapshot: {len(data['files'])} file(s) under {home}")
            return 0
        elif a.cmd == "check-install":
            before = prev = None
            if a.before:
                snap = json.loads(Path(a.before).read_text(encoding="utf-8"))
                before = snap["files"]
                prev = bytes.fromhex(snap["instruction_hex"]) if snap.get("instruction_hex") is not None else None
            fails = check_install(Path(a.home), before, prev)
        elif a.cmd == "check-undo":
            snap = json.loads(Path(a.before).read_text(encoding="utf-8"))
            prev = bytes.fromhex(snap["instruction_hex"]) if snap.get("instruction_hex") is not None else None
            fails = check_undo(Path(a.home), snap["files"], prev)
        else:
            reference_install(SEED, Path(a.home), dict(x.split("=", 1) for x in a.answer), a.left_out, a.mode, a.date)
            print(f"installed into {Path(a.home) / FOLDER}")
            return 0
    except Refuse as e:
        print(f"REFUSED {e}")
        return 2
    except (OSError, ValueError, KeyError) as e:
        print(f"could not run: {type(e).__name__}: {e}")
        return 2
    for f in fails:
        print(f)
    print(f"{a.cmd}: {'pass' if not fails else str(len(fails)) + ' failure(s)'}")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
