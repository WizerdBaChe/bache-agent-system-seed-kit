# BUILD SPEC - bache-agent-system-seed-kit: a text-only seed of an agent working-rules system

Audience: an agent (or a builder) who will install, adapt, check or rebuild the seed. English.
The normative sources are `seed/SETUP-AND-UPGRADE.md` (how an install happens) and the code in `verify/seedkit.py`
(what the checks accept). This spec is their contract summary plus everything that is about the PACK (layout,
budgets, acceptance, environment, declared edits). Where this file and `seed/SETUP-AND-UPGRADE.md` disagree, the
latter wins and this file has a defect. Where this file and `verify/seedkit.py` disagree on what a check accepts,
the code wins.

## 1. Purpose and non-goals

Purpose: give a newcomer to Claude Code a small set of working rules (when to commit, when to ask, what counts as
done, how to hand work to another agent) that an agent can install into the user's config home by following a written
procedure, without a script, without asking the user for a path, and without touching anything the user already has.
It is "BaChe's personal system; a design to consult, not a standard", in its most basic shareable edition.

Non-goals (each is a decision, not an omission):

- No hooks, tools, skills or memory. Every seed rule is process-only; `seed/GROW.md` says when a rule has earned a guard.
- No project-scope install in v1.0.2: the seed installs at user level only.
- No attempt to make an agent obey the rules. The controls check the package and the shape of an install.
- Not a replacement for a mature rule set. An owner who already has one should read the seed, not install it
  (`seed/SETUP-AND-UPGRADE.md` Part D).
- No claim for agents other than Claude Code beyond the inline mode (section 8).

## 2. Layout

```text
seed/                      installable; self-contained; 12 files + SEED-MANIFEST.json
  core.md                  always loaded; conditional rules by situation
  ops/OPS.md               entry, six hard rules, routing table
  ops/00-maintenance-core.md   nine rules for changing rule files
  ops/10-command-loop.md   steps 0-8
  ops/20-dispatch.md       handing work to another agent
  ops/30-judgment.md       R1-R8
  PHILOSOPHY.md            ten beliefs (zh-TW, non-normative)
  questions.json           the install questions, defaults, preference lines
  owner-zone.template.md   the text appended to the owner's instruction file
  SETUP-AND-UPGRADE.md     Part A properties, Part B first build, Part C upgrade, Part D limits
  PERSONALIZE.md           agent part (English) + owner part (zh-TW)
  GROW.md                  stages 0-7 of growing past the seed
  SEED-MANIFEST.json       sha256 + bytes per file, kit name, version
reference-impl/            read-only; seven origin files, byte copies apart from the declared edits (section 9); never installed
verify/                    seedkit.py, run_controls.py, unshipped_paths.txt, recorded runs
docs/                      this spec, EVIDENCE.md, DEVELOPER.md, assets/
README.md, README.en.md, AGENTS.md, llms.txt, CHANGELOG.md, LICENSE, LICENSE-DOCS, THIRD_PARTY_NOTICES.md
```

Self-contained means: a seed file cites only other seed files, the owner's `CLAUDE.md`, or `install-record.json`
(`CITE_NOT_SEED`, `verify/seedkit.py:50`); a cite is a `.md` or `.json` name in backticks or a Markdown link target,
with or without `#anchor`; it carries no machine path and no cite of tooling the seed does not
carry (control K2).

## 3. The install contract

What an install produces in the config home (the folder holding the user's `CLAUDE.md`):

1. **The seed folder `bache-seed/`** (`FOLDER`, `verify/seedkit.py:33`): every file listed in `seed/SEED-MANIFEST.json`
   plus the manifest, byte-identical, keeping the `ops/` subfolder, plus `install-record.json`.
2. **The owner zone**, appended to the END of the instruction file: the heading `## My working preferences`
   (`ZONE_HEADING`, `verify/seedkit.py:39`), a comment line, then one preference line per question answer, from
   `seed/owner-zone.template.md` with each `{{id}}` replaced by the `line` of the chosen option and `{{install_date}}`
   by the date. A topic the owner already wrote about keeps the owner's line; the seed's preference line for it is
   dropped (recorded in `left_out` and `conflicts`).
3. **The managed block**, directly after the zone: three lines. The first starts with `<!-- bache-seed:begin`
   (`BEGIN`, `verify/seedkit.py:37`), the last is exactly `<!-- bache-seed:end -->` (`END`, `:38`), and the middle
   line is `@bache-seed/core.md` (`IMPORT_LINE`, `:40`). In inline mode the middle line is replaced by one opening line
   that says the seed files are in the `bache-seed` folder beside the instruction file (`INLINE_NOTE`,
   `verify/seedkit.py:276`), an empty line, and the text of `core.md`, so the block is longer than three lines. An
   instruction file that does not exist is created. The bytes before the appended text are unchanged.
4. **Nothing else is touched:** no settings file, no hook, no existing file other than the append of items 2 and 3,
   nothing outside `bache-seed/` and the instruction file.
5. **The record** `bache-seed/install-record.json` has these keys (`RECORD_KEYS`, `verify/seedkit.py:66-68`):
   `kit`, `version`, `installed`, `config_home`, `resolved_by`, `mode`, `instruction_file`,
   `instruction_file_existed`, `answers`, `answered_by`, `left_out`, `conflicts`, `files`, `owner_modified`,
   `uninstall`. `mode` is `import` or `inline`; `answered_by` maps each question id to `probe`, `owner` or `default`;
   `files` maps a seed path (relative to the seed folder) to its sha256 (or `"not computed"` when no hash tool exists);
   each `conflicts` item has `topic`, `owner_line` and `resolution`.
6. **Undo** is two actions: delete `bache-seed/`, remove the lines from the begin marker to the end marker (both
   marker lines included) with the one empty line the install put before them. An agent carried it out once
   (`verify/drill_run.txt` D4, owner zone kept), and K8 checks it in import and inline mode. The owner zone stays,
   because it is the owner's; removing that section too is a full removal.
7. **A new session is needed**: rules load at session start.

Installing needs no Python, no git and no script (A7). `verify/seedkit.py reference-install` is the same procedure
written as code so that the controls have a known-good install to mutate; it is not the way an agent installs.

## 4. Properties A1-A9 (normative text: `seed/SETUP-AND-UPGRADE.md` Part A)

| id | property in one line |
|---|---|
| A1 | No path is asked of the owner and none is assumed: the config home is probed (section 8) and printed in the plan |
| A2 | An install only adds; the only change to an existing file is the appended owner zone and managed block, after the owner saw the text and said yes |
| A3 | One namespace: everything else the install writes is inside `bache-seed/` |
| A4 | Seed files arrive byte-identical (file copy, never retyped); hashes equal the manifest; personalisation lives in the owner zone |
| A5 | A question the owner cannot answer is not a question: only `questions.json`, one batch, at most `max_asked`, recommended answer marked, "not sure" takes the default |
| A6 | Show first: the plan (Part B step 5) and a yes before the first write; the yes covers exactly what the plan lists |
| A7 | No program is required to install |
| A8 | Every install leaves `install-record.json` and can be undone in two actions |
| A9 | A step is done when its acceptance line holds, checked by looking |

Part B is the first build in eight steps (get the files and read, resolve config home, inventory, find conflicts, show plan and
questions, write, record, verify and report), each with an acceptance line. Part C (C1-C7) is the upgrade: released
version only, compare hashes first, replace only what changed, archive not delete, owner zone untouched, stop and ask
on a missing record or an unknown hash. Which of these a script can read off a finished install is in
`docs/EVIDENCE.md` "Enforcement map".

## 5. Questions contract (`seed/questions.json`)

- `schema` 1; `max_asked` 3; `unsure_answers` lists the phrases that take the default (English and Chinese).
- Five questions. Three are `ask` and go out in ONE batch with the default marked: `explain_level` (default
  `beginner`), `autonomy` (default `balanced`, three options), `work_focus` (default `mixed`). Two are `probe` and are
  answered by looking, never asked: `reply_language` (the language the install request was written in; free text with
  a `{value}` slot) and `git` (run git's version command; `present` or `absent`, default `absent`).
- Every question has a default. An option's `default` is one of its options. An option's `line` is non-empty and holds
  no `{{slot}}`. A free-text question has a `line` with `{value}`. A `probe` question has probe text.
- An `ask` question has at least two options, a `changes` sentence, `zh-TW` and `en` wording for the question and
  for every option, and its default option is marked `建議` (zh-TW) and `recommended` (en).
- The template and the questions name the same slots: every `{{id}}` in `owner-zone.template.md` is a question id or
  `install_date`, and each question id appears in the template exactly once. Rendering the default answers leaves no
  slot and exactly one managed block. All of this is `check_questions`, `verify/seedkit.py:157` (control K3); the recommended mark is the exact
ending `（建議）` / `(recommended)` on the default option's labels and on no other option.

## 6. Budgets (`verify/seedkit.py:44-46`, control K4)

| item | limit | measured in this release |
|---|---|---|
| `seed/core.md` | 8,192 B and 200 lines | 6,216 B, 104 lines |
| each file under `seed/ops/` | 8,192 B | largest 6,400 B (`ops/30-judgment.md`) |
| the seed in total (12 files, manifest excluded) | 65,536 B | 52,411 B |

`core.md` is loaded in every session, so its budget is the one that matters: the docs recommend under 200 lines per
`CLAUDE.md` file. Over budget means moving text to an on-demand file, never squeezing wording
(`seed/ops/00-maintenance-core.md` rule 5).

## 7. Acceptance K1-K8 (`python -X utf8 verify/run_controls.py <a-new-empty-dir>`)

Each control runs the real check on the shipped seed (must pass) and on a copy with planted defects (must fail), and
prints both asserted values, not only the verdict. A line ending `-> UNDT` could not be decided on this machine and
is not a pass. The scratch folder must not exist or be empty and must not overlap the repo. Evidence rung: example
scenarios with known-bad mutants, with K3 and K5 deriving their mutants from the artifact and K4 taking each mutant's size from the shipped seed.

| id | good side asserts | planted side asserts |
|---|---|---|
| K1 cite closure | the shipped seed has 0 dangling cites | `core.md` plus five cites of missing files (two backticked names, a Markdown link, two cites carrying a `#anchor`; the file is checked, not the anchor): exactly 5 dangling |
| K2 no machine path or tooling cite | 0 hits in the shipped seed | `GROW.md` plus twelve lines: a drive-letter path, `~/x` after a space, after `=` and after `[`, `$HOME`, `$USERPROFILE`, `%HOME%`, `%USERPROFILE%`, `$env:USERPROFILE`, `/mnt/c/x`, a bare `/mnt/c` and a `tools/...` cite: exactly 12 hits |
| K3 questions a beginner can answer | 0 failures, 3 asked of max 3 | per asked question: default option removed, recommended mark removed, mark negated ("not recommended"), a second option marked; one well-formed question too many (with its slot, so only the count limit can catch it, and it must be caught by that code alone); one template slot with no question, one slot twice; on the first asked or probe question: a duplicate id, an unknown mode, a probe without text, no `changes`, no default, one option left, wording missing and a label missing (per language), a slot inside an option line, a free-text line without `{value}`: each caught by its own code (27 of 27) |
| K4 budgets | 0 over | four copies, each crossing exactly one limit by a size taken from the shipped seed (core bytes, core lines, one `ops/` file, seed total): each caught alone by its own code (4 of 4) |
| K5 manifest | 0 mismatches; manifest version equals the top `## vN.N.N` entry of `CHANGELOG.md` | for each seed file, flip its first byte: the check names exactly that file (12 of 12); a change log whose top entry is another version: `manifest-version`; the manifest removed: `manifest-missing` |
| K6 install check | install into an empty home, into a home with existing rules, settings and a rules folder (the owner's language line kept), and in inline mode: 0 failures in all three; the existing rules hold a double-brace word of the owner's that must not be read as a slot; the checker's inline opening line is the sentence in the seed text | 22 mutants, each caught by its own failure code: 20 of the existing-home install (record not JSON, a record key gone, an old record version, an unknown record mode, an answer gone, a second owner-zone heading, the old bytes not supplied, the import line changed, the manifest gone, the instruction file gone, slot left, two blocks, seed file edited, record missing, settings file touched, old rules rewritten, import target gone (both `seed-file-missing` and `import-target`), answer not an option, preference line gone, stray file in the home) and 2 of the inline install (text that differs from `core.md`, opening line gone): 22 of 22 |
| K7 links | the shipped seed walks clean | a junction (Windows) or symlink inside a seed copy is refused by name when the manifest is built, the outside file is not shipped and is untouched; `UNDT` when a link cannot be created |
| K8 undo | Part A8 done literally on a home with rules (owner zone kept, and full removal), on an empty home and on an inline-mode install: `check_undo` reports 0 failures in all four | 9 mutants, each caught by its own code: seed folder left, marker lines left, a bare import line left, an earlier file changed, the old rules rewritten, a stray file, other text after the owner zone, a line before it, the inline `core.md` text left: 9 of 9 |

Exit 0 when every control is ok (`UNDT` is counted, not hidden), 1 when one failed, 2 when it could not run.
The checks are the functions of `verify/seedkit.py`; the controls are in `verify/run_controls.py`. Exact line
numbers: `docs/EVIDENCE.md` "Enforcement map".

## 8. Environment adaptation

- **Config home:** the environment variable `CLAUDE_CONFIG_DIR` if it is set, otherwise `.claude` under the user's
  home folder (on Windows `%USERPROFILE%\.claude`). `CLAUDE_CONFIG_DIR` moves every `~/.claude` path
  (https://code.claude.com/docs/en/claude-directory.md). Probe, print the resolved absolute path in the plan, record
  how it was found in `resolved_by`. Never ask.
- **Import versus inline mode:** Claude Code loads `@path` imports in `CLAUDE.md`; relative paths resolve against the
  importing file, the maximum depth is 4, and imports are not parsed inside code spans or blocks; user-level imports
  need no approval dialog (https://code.claude.com/docs/en/memory.md). Where that is true, the managed block holds the
  import line. Where the agent cannot be shown to load imports, use inline mode: the block carries the opening line and the
  text of `core.md`, and the same compare-first rule applies to it on upgrade (Part C5).
- **Other agents:** the instruction file's name and whether imports work are that agent's facts; find them in its
  documentation, use inline mode when unsure, and tell the owner this combination was not drilled. Only Claude Code
  was drilled.
- **Cowork desktop sessions** skip user-scope imports that resolve outside the working directory (Claude Code docs),
  so the import line may not load there; use inline mode if that is the surface.
- **Hash tools:** PowerShell `Get-FileHash -Algorithm SHA256`, `sha256sum` or `shasum -a 256`; with none of them,
  compare byte counts and record `"not computed"`.
- **Python** is needed only for `verify/` (3.10 or newer, standard library only).

## 9. Declared edits in `reference-impl/` (everything else is byte-identical to the origin)

`reference-impl/` holds seven origin files at origin commit 15c114a (`CLAUDE.md`, `PHILOSOPHY.md`, `ops/OPS.md`,
`ops/00-maintenance-core.md`, `ops/10-command-loop.md`, `ops/20-dispatch.md`, `ops/30-judgment.md`; 128,787 B).
Between v1.0.0 (origin 2c1acbe) and v1.0.1 (747c38a) the origin changed one of them: 11 lines added to
`ops/10-command-loop.md`. Between v1.0.1 and v1.0.2 it changed all seven (297 lines added, 270 removed).
The maintainer's release script applies exactly these edits and checks that each hit count matches (it did, at
15c114a); the original strings are held there, not here. `.gitattributes` marks the folder `-text` so no line-ending conversion touches it.

| id | file | what changed | count |
|---|---|---|---|
| E1 | `PHILOSOPHY.md` | the owner's school, named as the site of two worked examples, became "a course-notes site / course-notes tables" (in Chinese) | 2 |
| E2 | `PHILOSOPHY.md` | the owner's OS account name inside two migration examples became `<user>` | 2 |
| E3 | `ops/20-dispatch.md` | an organisation named as the first user of an agent definition became "a research project's build round" (in Chinese) | 1 |
| E4 | `ops/20-dispatch.md` | the share root in the external-dispatch redline became `<SHARE_ROOT>` | 1 |
| E5 | `ops/30-judgment.md` | retired at v1.0.2 (it removed a private folder named in an invalid-escape example; the origin no longer carries that string, so no edit is declared and none applies; v1.0.0 and v1.0.1 carried it with count 1) | 0 |
| R1 | all | the owner's notes vault name became `<NOTES_VAULT>` | 0 (was 2 at v1.0.1; the origin no longer carries it) |
| R2 | all | the config home as an absolute path became `<CLAUDE_HOME>` | 3 |
| R3 | all | the owner's workspace root became `<WORKSPACE>/` | 2 |
| R4 | all | a pointer into one of the owner's sessions (the word quote-ref followed by an id) became `quote-ref <ref>` | 2 |
| R5 | all | a short session id after the word session became `session <id>` | 1 (was 2 at v1.0.1) |

Left as they are, on purpose: the names of the author's own tools, skills and project folders that the origin files
cite (the list of cited paths that do not ship is `verify/unshipped_paths.txt`), short commit ids of the author's
private config repository (they resolve nowhere public), and the name the author gives the assistant.

The seed files under `seed/` are condensed rewrites, not byte copies; they carry none of these placeholders.

## 10. Versioning and what later versions must keep

- A version is a `## vX.Y.Z (date)` entry at the top of `CHANGELOG.md`; `seed/SEED-MANIFEST.json` carries the same
  version (control K5 fails when they differ). The manifest is regenerated by `python -X utf8 verify/seedkit.py
  manifest --version X.Y.Z`.
- Upgrades are by released tag (v1.0.0 was the first), never by a moving branch (Part C1).
- **The contract later versions keep** (`CHANGELOG.md` v1.0.0): the seed folder name `bache-seed`, the two marker
  lines of the managed block, and the keys of `install-record.json`. A later version that changes any of the three
  says so in its change log and in this section.
- The owner zone is never touched by an upgrade; a new question in a later version is asked under A5 and an existing
  answer is never asked again (C4). The upgrade path itself has never run on a real install (v1.0.1 is the first version to upgrade to),
  and section 7 proves nothing about it.
