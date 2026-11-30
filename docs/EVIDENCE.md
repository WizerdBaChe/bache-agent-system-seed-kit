# Evidence (EVIDENCE)

What this release measured, where each seed file comes from, which rules code enforces and which only an agent
reading them carries, and what is not claimed. Line numbers refer to `verify/seedkit.py` and `verify/run_controls.py`
of v1.0.1 and are refreshed at every release.

## Measured in this release

Environment: Windows 11, Python 3.12.7 (the controls need Python 3.10 or newer, standard library only).
`python -X utf8 verify/run_controls.py <new-empty-dir>` printed `controls: 8 of 8 ok, 0 undetermined, 0 failed`. Every
line prints both asserted values:

| id | good side (the shipped seed) | planted side (a copy with a known defect) |
|---|---|---|
| K1 cite closure | 0 dangling cites | 5 dangling (5 planted: two backticked names, a Markdown link, two `#anchor` cites) |
| K2 no machine path or tooling cite | 0 hits | 9 hits (9 planted lines: a drive path, `~/x` after a space, `=` and `[`, `$HOME`, `%USERPROFILE%`, `$env:USERPROFILE`, `/mnt/c`, a tooling cite) |
| K3 questions a beginner can answer | 0 failures; 3 asked of max 3 | 14 of 14 planted defects caught by their own code (per asked question: default gone, mark removed, mark negated, a second option marked; plus one question too many, caught by the count limit alone, and a slot without a question) |
| K4 size budgets | 0 over: `core.md` 6,282 B / 104 lines, largest `ops/` file 6,358 B (`ops/30-judgment.md`), seed total 52,435 B in 12 files, against 8,192 B / 200 lines, 8,192 B and 65,536 B | 4 of 4 limits caught alone by their own code (core bytes, core lines, one `ops/` file, seed total) |
| K5 manifest | 0 mismatches; version 1.0.1 equals the top of `CHANGELOG.md` | 12 of 12 one-byte changes named by file; a change log whose top is 9.9.9 gives `manifest-version` |
| K6 install check | empty home, home with existing rules (the owner's language line kept), inline mode: 0+0+0 failures; the inline opening line is the sentence in the seed text | 11 of 11 planted defects caught by their own failure code (a removed `core.md` gives both `seed-file-missing` and `import-target`) |
| K7 links | the shipped seed walks clean | a junction inside a seed copy is refused by name; the outside file is not listed by the lenient walk and stays untouched |
| K8 undo | Part A8 done literally on a home with rules (owner zone kept, and full removal) and on an empty home: 0+0+0 failures | 6 of 6 planted defects caught by their own code (folder left, markers left, an earlier file changed, the old rules rewritten, a stray file, other text left) |

Evidence rung: example scenarios with known-bad mutants (rung 0 of a verification ladder), with K3 and K5 deriving
their mutants from the artifact (every asked question, every seed file) and K4 taking each mutant's size from the
shipped seed. This shows that each check fires on a defect of its class and passes the shipped seed. It does not show
that an agent obeys a rule (see "Not claimed"). One control was also checked from the other side: with the
question-count limit switched off in a scratch copy, K3 turned red (`verify/controls_run.txt`, last lines).

The recorded runs are four files: `verify/controls_run.txt` (the control transcript on the working tree; the table
above repeats its values), `verify/fresh_clone_run.txt` (the same controls from a fresh clone under an empty home),
`verify/drill_run.txt` (agents following `seed/SETUP-AND-UPGRADE.md` by hand: three installs checked afterwards by
`python -X utf8 verify/seedkit.py check-install <config-home> --before <snapshot>`, one undo checked by
`seedkit.py check-undo`; it also lists what the drills did not cover) and `verify/load_run.txt` (a new headless Claude
Code session asked which instruction files it was given: with the install it names `core.md` and quotes its first
line, with `core.md` removed it answers `CORE NOT LOADED`). Quote drill and load results from those files; this page
does not restate them.

## Origin

`reference-impl/` is the origin: seven files copied byte for byte and then changed only by the declared edits of
`docs/BUILD-SPEC.md` section 9. Each seed file below is a condensed rewrite, not a copy. The condensation was done by
the author's agent; no check compares a seed rule with its origin line by line, and no such review is on record, so a
seed rule may have lost nuance. Read the origin file when a seed rule looks thin.

| seed file | condenses |
|---|---|
| `seed/core.md` | `reference-impl/CLAUDE.md` (the always-loaded rules, reduced to conditional rules a stranger can use without the author's tools) |
| `seed/ops/OPS.md` | `reference-impl/ops/OPS.md` (entry, hard rules, routing table) |
| `seed/ops/00-maintenance-core.md` | `reference-impl/ops/00-maintenance-core.md` |
| `seed/ops/10-command-loop.md` | `reference-impl/ops/10-command-loop.md` |
| `seed/ops/20-dispatch.md` | `reference-impl/ops/20-dispatch.md` |
| `seed/ops/30-judgment.md` | `reference-impl/ops/30-judgment.md` |
| `seed/PHILOSOPHY.md` | `reference-impl/PHILOSOPHY.md` (ten beliefs; the full version is the origin) |
| `seed/SETUP-AND-UPGRADE.md`, `seed/questions.json`, `seed/owner-zone.template.md`, `seed/PERSONALIZE.md`, `seed/GROW.md` | no origin counterpart is claimed: written for this kit, against five failure classes seen when a bigger pack was installed directly (paths, questions a beginner cannot answer, setting collisions with existing config, hooks or tools that do not run, the reader's agent not using the rules) |

The origin files cite many tools, hooks, lessons and rule files that are not shipped: `verify/unshipped_paths.txt`.

## Enforcement map

"Code" means a function in `verify/seedkit.py` returns a `FAIL` line, and the control in `verify/run_controls.py` proves
it fires on a planted defect. "Process only" means the rule is text an agent reads and follows; no script rules on it.
The seed ships no hook, so every rule inside `seed/` is process only unless a row below names a line. A property that
code reads off a finished install is checked only when `check-install` is run; an agent that installs by hand never
has to run it.

**Package properties**

| property (where stated) | enforcement | location |
|---|---|---|
| Every file a seed file cites is a seed file: a `.md` or `.json` name in backticks or as a Markdown link target, with or without `#anchor` (`docs/BUILD-SPEC.md` section 2) | code (K1) | `verify/seedkit.py:118` `check_cites`, patterns `:51-55`; control `verify/run_controls.py:46` |
| No machine path and no cite of tooling the seed does not carry (section 2) | code (K2) | `verify/seedkit.py:142` `check_machine`, patterns `:56-63`; control `verify/run_controls.py:58` |
| Each question has a default, a marked recommendation, two languages; at most `max_asked` asked; template and questions share the same slots (section 5) | code (K3) | `verify/seedkit.py:157` `check_questions` (count `:166-167`; recommended mark `:194-201`: the default's label ends with exactly `（建議）` and `(recommended)`, `REC_MARK` `:65`, and no other option carries it); control `verify/run_controls.py:70` |
| `core.md` at most 8,192 B and 200 lines; each `ops/` file at most 8,192 B; seed at most 65,536 B (section 6) | code (K4) | limits `verify/seedkit.py:44-46`; `check_budgets` `:216` (core bytes `:222-223`, core lines `:224-225`, each ops file `:226-228`, total `:231-232`); control `verify/run_controls.py:126` |
| The manifest equals the files and its version is the top `CHANGELOG.md` entry (section 10) | code (K5) | `verify/seedkit.py:244` `check_manifest`, `changelog_version` `:236`; control `verify/run_controls.py:152` |
| A junction or symlink inside the seed is refused by name, never walked into (section 2) | code (K7) | `verify/seedkit.py:83` `walk_files` (refusal `:93`); control `verify/run_controls.py:243` |
| A finished install has the shape of section 3 | code (K6), see the install rows below | `verify/seedkit.py:332` `check_install`; control `verify/run_controls.py:175` (the 11 mutants `:217-231`) |
| An undo leaves the home as Part A8 says: no seed folder, no marker or import line, every earlier file as it was, the instruction file's old bytes plus at most the owner zone | code (K8), only when run with `--before <snapshot>` taken before the install | `verify/seedkit.py:421` `check_undo` (folder `:427`, block `:439`, earlier files and stray files, prefix, extra text `:446-448`); control `verify/run_controls.py:296` (the undo as written `:280`, the 6 mutants `:330-339`) |
| `reference-install` refuses a folder that already holds `bache-seed/` (it is an upgrade, not a first build) | code, in the reference install only; the by-hand procedure has Part B step 3 as text | `verify/seedkit.py:301-302` |

**What `check-install` reads off a finished install (SETUP Part A)**

| property | enforcement | location |
|---|---|---|
| A2 An install only adds: no existing file changed or removed | code, only when run with `--before <snapshot>` | `verify/seedkit.py:410` `touched-existing` |
| A2 The owner's earlier instruction text is an unchanged prefix | code, only when the old bytes are supplied | `verify/seedkit.py:417` `prefix-changed`; `:414-415` `prefix-unchecked` |
| A2 One owner-zone heading, exactly one managed block in order, import line, or in inline mode the opening line followed by text equal to `core.md`, no `{{slot}}` left in the appended text, each answered preference line present | code | `verify/seedkit.py:377-378`, `:387-390`, `:381-386`, `:392-395`, `:396-397`, `:398-403` |
| A3 One namespace: nothing written outside `bache-seed/` and the instruction file | code, only with `--before` | `verify/seedkit.py:413` `wrote-outside` |
| A4 Seed files byte-identical to the manifest (unless recorded in `owner_modified`) | code | `verify/seedkit.py:359` (missing), `:361` (changed) |
| A8 The record exists, is readable JSON, has every key, matches the manifest version, mode is `import` or `inline` | code | `verify/seedkit.py:342` (missing), `:347` (unreadable), `:348-350` (keys, `RECORD_KEYS` `:66-68`), `:351-354` (version, mode) |
| `owner_modified` and `left_out` excuse a changed seed file or a missing preference line | code, read from the record being checked | `verify/seedkit.py:355`, `:361`. The record checks itself here: a record that lists every file as `owner_modified` hides every edit. That fits the threat model (a careless agent, not a hostile one) and is why the record is called unsigned |
| A5 Every question has a recorded answer that is one of its options | code (the record only) | `verify/seedkit.py:368`, `:370` |

**The seed's working rules**

| rule (where stated) | enforcement | location |
|---|---|---|
| `core.md` conditional rules: when work lands on disk; running commands; deciding whether to ask; claiming done; something fails; proposing or creating; cleaning up and reports; several steps or handed on; writing for the owner (the tenth situation, changing any rule file or these rules, is the next row) | process only | none |
| `core.md` "files in this folder are never edited" | process only; an edit of an installed seed file is visible to `check-install` as `seed-file-changed` unless recorded as `owner_modified` | `verify/seedkit.py:361` |
| `core.md` sends any rule-file edit to `ops/00-maintenance-core.md`, also outside multi-step work | process only; that the cited file exists is K1 | none |
| `core.md` is small enough to load every session | code (size only, not content) | `verify/seedkit.py:222-225` |
| `core.md` actually loads in a new session through the import line | measured once, not enforced: `verify/load_run.txt` (a project folder, Claude Code 2.1.332, with a control whose `core.md` was removed) | none |
| `ops/OPS.md` hard rules 1-6 (coordinator does no fieldwork; acceptance before method; the author is never the verifier; two retries; ask about values; a delegated agent never writes rule files) | process only | none (`ops/OPS.md` says so itself: the seed ships no hooks) |
| `ops/OPS.md` routing table | process only; a cited file that does not exist is caught by K1 | `verify/seedkit.py:118` |
| `ops/00-maintenance-core.md` rules 1-9 (tiers; two records; one rule one home; enforcement by shape; budgets; archive not delete; removal has consumers; re-measure inherited numbers; extendable mechanisms) | process only, except the size part of rule 5 for the seed's own files | rule 5 size: `verify/seedkit.py:222-232` |
| `ops/10-command-loop.md` steps 0-8 | process only | none |
| `ops/20-dispatch.md` (who does what; the five parts of a hand-off; choosing a level; worker failure; what comes back; brief shapes) | process only | none |
| `ops/30-judgment.md` R1-R8 (escalate; done means evidence; ask or decide; the approach is wrong; minimum checks; taste calls; where to check a fact; two passes) | process only | none |
| `SETUP-AND-UPGRADE.md` A1 no path asked or assumed | process only (`check-install` checks only that the record has a `config_home` key; it reads neither the value nor how it was found) | none |
| A6 show first, a yes before the first write | process only | none |
| A7 no program required | process only | none |
| A9 a step is done when its acceptance line holds | process only | none |
| Part B steps 1-7 | process only (step 8's file, block and slot checks are the rows above) | none |
| Part C upgrade C1-C7 (released version, compare first, replace only what changed, owner zone untouched, stop on an unknown hash) | process only; the upgrade path has never run | none |
| Part D limits | statement, not a rule | none |
| `PERSONALIZE.md` (how questions are asked, how a preference is added) | process only | none |
| `GROW.md` stages 0-7 and principles | process only | none |
| `PHILOSOPHY.md` ten beliefs | non-normative | none |

## Not claimed

- Every seed rule is process only. The controls check the PACKAGE (closure, budgets, questions, install shape), not
  whether an agent obeys a rule. A passing run says nothing about an agent's behaviour in a session.
- Drilled on Claude Code only (three drills, `verify/drill_run.txt`). Other agents run in inline mode, which was not
  drilled. Cowork desktop sessions skip user-scope imports that resolve outside the working directory (Claude Code
  documentation), so the import line may not load there.
- What the drills did not cover: the drill agents were handed the kit as a folder on disk, so getting the files from
  the repository address (Part B step 1) was not drilled; the config-home variable was stated to them and the
  fallback to `.claude` under the home folder was not exercised; the three things to try in step 8 were not run by an
  agent; a machine without git, an owner who answers question by question, and the wording changed after the last
  install drill were not drilled. Undo was drilled once (D4, owner zone kept).
- Loading was measured once, in a project folder, not in a config home (a new config home needs its own sign-in):
  `verify/load_run.txt`. That shows the import line resolves and `core.md` reaches a new session on Claude Code
  2.1.332; it does not show the user-scope placement, other versions or other models.
- Not yet installed on a real newcomer's machine. The upgrade path (Part C) has never run on a real install; v1.0.1 is
  the first version anyone can upgrade to.
- The controls need Python 3.10 or newer by the syntax they use; they ran on 3.12.7 only, so the 3.10 floor is not
  measured.
- No project-scope install in v1.0.1. An owner with a mature rule set should read the seed, not install it.
- Threat model: a careful or careless installing agent, not a hostile one. `install-record.json` is unsigned, and
  `check-install` is a screen: an agent that skips it is not stopped.
- `seed/ops/*` and `seed/core.md` are condensed rewrites of the origin files and may have lost nuance;
  `reference-impl/` is the full text.
- `check-install` reads the A2, A3 and prefix properties only when given the snapshot taken BEFORE the install; run
  without it, those three rows are not checked.
- The controls ran on Windows 11 and Python 3.12.7 only. K7 needs permission to create a link and prints `UNDT` when it
  cannot; that is not a pass.
