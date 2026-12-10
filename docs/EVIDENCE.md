# Evidence (EVIDENCE)

What this release measured, where each seed file comes from, which rules code enforces and which only an agent
reading them carries, and what is not claimed. Line numbers refer to `verify/seedkit.py` and `verify/run_controls.py`
of v1.0.2 (both files are unchanged since v1.0.1) and are refreshed at every release. The agent drills and the load
measurement below were taken on v1.0.1; the 12 seed files are byte-identical in v1.0.2, so they were not repeated.

## Measured in this release

Environment: Windows 11, Python 3.12.7 (the controls need Python 3.10 or newer, standard library only).
`python -X utf8 verify/run_controls.py <new-empty-dir>` printed `controls: 8 of 8 ok, 0 undetermined, 0 failed`. Every
line prints both asserted values:

| id | good side (the shipped seed) | planted side (a copy with a known defect) |
|---|---|---|
| K1 cite closure | 0 dangling cites | 5 dangling (5 planted: two backticked names, a Markdown link, two cites carrying a `#anchor`; the file is checked, not the anchor) |
| K2 no machine path or tooling cite | 0 hits | 12 hits (12 planted lines: a drive path, `~/x` after a space, `=` and `[`, `$HOME`, `$USERPROFILE`, `%HOME%`, `%USERPROFILE%`, `$env:USERPROFILE`, `/mnt/c/x` and a bare `/mnt/c`, a tooling cite) |
| K3 questions a beginner can answer | 0 failures; 3 asked of max 3 | 27 of 27 planted defects caught by their own code (per asked question: default gone, mark removed, mark negated, a second option marked; one question too many, caught by the count limit alone; a slot without a question, a slot twice; a duplicate id, an unknown mode, a probe without text, no `changes`, no default, one option left, wording and a label missing per language, a slot inside an option line, a free-text line without `{value}`) |
| K4 size budgets | 0 over: `core.md` 6,216 B / 104 lines, largest `ops/` file 6,400 B (`ops/30-judgment.md`), seed total 52,411 B in 12 files, against 8,192 B / 200 lines, 8,192 B and 65,536 B | 4 of 4 limits caught alone by their own code (core bytes, core lines, one `ops/` file, seed total) |
| K5 manifest | 0 mismatches; version 1.0.2 equals the top of `CHANGELOG.md` | 12 of 12 one-byte changes named by file; a change log whose top is 9.9.9 gives `manifest-version`; a removed manifest gives `manifest-missing` |
| K6 install check | empty home, home with existing rules (the owner's language line kept), inline mode: 0+0+0 failures; the inline opening line is the sentence in the seed text | 22 of 22 planted defects caught by their own failure code: one per install failure code (a removed `core.md` gives both `seed-file-missing` and `import-target`; the managed-block code has three mutants, one per branch) |
| K7 links | the shipped seed walks clean | a junction inside a seed copy is refused by name; the outside file is not listed by the lenient walk and stays untouched |
| K8 undo | Part A8 done literally on a home with rules (owner zone kept, and full removal), on an empty home and on an inline-mode install: 0+0+0+0 failures | 9 of 9 planted defects caught by their own code (folder left, markers left, a bare import line left, an earlier file changed, the old rules rewritten, a stray file, text after the owner zone, text before it, inline `core.md` text left) |

Evidence rung: example scenarios with known-bad mutants (rung 0 of a verification ladder), with K3 and K5 deriving
their mutants from the artifact (every asked question, every seed file) and K4 taking each mutant's size from the
shipped seed. This shows that each check fires on a defect of its class and passes the shipped seed. It does not show
that an agent obeys a rule (see "Not claimed"). Four checks were also switched off in a scratch copy to
see the control turn red: the question-count limit (K3), the record-mode check (K6), the import-line clause of the
undo check (K8) and the `changes` check (K3); each named control failed on the one mutant of that check
(`verify/controls_run.txt`, last lines).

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
seed rule may have lost nuance. Read the origin file when a seed rule looks thin. The two layers were cut at
different times: the seed condenses the origin as of the v1.0.1 cut (747c38a), while `reference-impl/` is the
origin at 15c114a, so the origin file can now show a different rule model than the seed rule it condensed (for
example rules bound by exit rather than by model tier); the seed is what installs, the origin file is reading material.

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

"Code" means a function in `verify/seedkit.py` returns a `FAIL` line, and the control in `verify/run_controls.py` plants
a defect for that failure code and requires the code to appear. One code has no mutant of its own: `render-default`
(`check_questions`), a last guard that can fire only when every other question check passes and the default
rendering still leaves a slot or a second block; no edit of `questions.json` reaches it without tripping an earlier
code first. "Process only" means the rule is text an agent reads and follows; no script rules on it.
The seed ships no hook, so every rule inside `seed/` is process only unless a row below names a line. A property that
code reads off a finished install is checked only when `check-install` is run; an agent that installs by hand never
has to run it.

**Package properties**

| property (where stated) | enforcement | location |
|---|---|---|
| Every file a seed file cites is a seed file: a `.md` or `.json` name in backticks or as a Markdown link target, with or without `#anchor` (`docs/BUILD-SPEC.md` section 2) | code (K1) | `verify/seedkit.py:119` `check_cites`, patterns `:52-55`; control `verify/run_controls.py:46` |
| No machine path and no cite of tooling the seed does not carry (section 2) | code (K2) | `verify/seedkit.py:143` `check_machine`, patterns `:56-64`; control `verify/run_controls.py:58` |
| Each question has a default, a marked recommendation, two languages; at most `max_asked` asked; template and questions share the same slots (section 5) | code (K3) | `verify/seedkit.py:158` `check_questions` (count `:167-168`; recommended mark `:196-202`: the default's label ends with exactly `（建議）` and `(recommended)`, `REC_MARK` `:66`, and no other option carries it); control `verify/run_controls.py:71` |
| `core.md` at most 8,192 B and 200 lines; each `ops/` file at most 8,192 B; seed at most 65,536 B (section 6) | code (K4) | limits `verify/seedkit.py:44-46`; `check_budgets` `:217` (core bytes `:223-224`, core lines `:225-226`, each ops file `:227-229`, total `:232-233`); control `verify/run_controls.py:157` |
| The manifest equals the files and its version is the top `CHANGELOG.md` entry (section 10) | code (K5) | `verify/seedkit.py:245` `check_manifest`, `changelog_version` `:237`; control `verify/run_controls.py:183` |
| A junction or symlink inside the seed is refused by name, never walked into (section 2) | code (K7) | `verify/seedkit.py:84` `walk_files` (refusal `:94`); control `verify/run_controls.py:296` |
| A finished install has the shape of section 3 | code (K6), see the install rows below | `verify/seedkit.py:333` `check_install`; control `verify/run_controls.py:209` (the 22 mutants `:258-284`) |
| An undo leaves the home as Part A8 says: no seed folder, no marker or import line, every earlier file as it was, the instruction file's old bytes plus at most the owner zone | code (K8), only when run with `--before <snapshot>` taken before the install | `verify/seedkit.py:422` `check_undo` (folder `:428`, block `:440`, earlier files and stray files, prefix, extra text before or after the owner zone `:446-449`); control `verify/run_controls.py:349` (the undo as written `:333`, in import and inline mode; the 9 mutants `:392-405`) |
| `reference-install` refuses a folder that already holds `bache-seed/` (it is an upgrade, not a first build) | code, in the reference install only; the by-hand procedure has Part B step 3 as text | `verify/seedkit.py:302-303` |

**What `check-install` reads off a finished install (SETUP Part A)**

| property | enforcement | location |
|---|---|---|
| A2 An install only adds: no existing file changed or removed | code, only when run with `--before <snapshot>` | `verify/seedkit.py:411` `touched-existing` |
| A2 The owner's earlier instruction text is an unchanged prefix | code, only when the old bytes are supplied | `verify/seedkit.py:418` `prefix-changed`; `:415-416` `prefix-unchecked` |
| A2 One owner-zone heading, exactly one managed block in order, import line, or in inline mode the opening line followed by text equal to `core.md`, no `{{slot}}` left in the appended text, each answered preference line present | code | `verify/seedkit.py:378-379`, `:388-391`, `:382-387`, `:393-396`, `:397-398`, `:399-404` |
| A3 One namespace: nothing written outside `bache-seed/` and the instruction file | code, only with `--before` | `verify/seedkit.py:414` `wrote-outside` |
| A4 Seed files byte-identical to the manifest (unless recorded in `owner_modified`) | code | `verify/seedkit.py:360` (missing), `:362` (changed) |
| A8 The record exists, is readable JSON, has every key, matches the manifest version, mode is `import` or `inline` | code | `verify/seedkit.py:343` (missing), `:348` (unreadable), `:349-351` (keys, `RECORD_KEYS` `:67-69`), `:352-355` (version, mode) |
| `owner_modified` and `left_out` excuse a changed seed file or a missing preference line | code, read from the record being checked | `verify/seedkit.py:356`, `:362` (`owner_modified`), `:365`, `:401` (`left_out`). The record checks itself here: a record that lists every file as `owner_modified` hides every edit. That fits the threat model (a careless agent, not a hostile one) and is why the record is called unsigned |
| A5 Every question has a recorded answer that is one of its options | code (the record only) | `verify/seedkit.py:369`, `:371` |

**The seed's working rules**

| rule (where stated) | enforcement | location |
|---|---|---|
| `core.md` conditional rules: when work lands on disk; running commands; deciding whether to ask; claiming done; something fails; proposing or creating; cleaning up and reports; several steps or handed on; writing for the owner (the tenth situation, changing any rule file or these rules, is the next row) | process only | none |
| `core.md` "files in this folder are never edited" | process only; an edit of an installed seed file is visible to `check-install` as `seed-file-changed` unless recorded as `owner_modified` | `verify/seedkit.py:362` |
| `core.md` sends any rule-file edit to `ops/00-maintenance-core.md`, also outside multi-step work | process only; that the cited file exists is K1 | none |
| `core.md` is small enough to load every session | code (size only, not content) | `verify/seedkit.py:223-226` |
| `core.md` actually loads in a new session through the import line | measured once, not enforced: `verify/load_run.txt` (a project folder, Claude Code 2.1.332, with a control whose `core.md` was removed) | none |
| `ops/OPS.md` hard rules 1-6 (coordinator does no fieldwork; acceptance before method; the author is never the verifier; two retries; ask about values; a delegated agent never writes rule files) | process only | none (`ops/OPS.md` says so itself: the seed ships no hooks) |
| `ops/OPS.md` routing table | process only; a cited file that does not exist is caught by K1 | `verify/seedkit.py:119` |
| `ops/00-maintenance-core.md` rules 1-9 (tiers; two records; one rule one home; enforcement by shape; budgets; archive not delete; removal has consumers; re-measure inherited numbers; extendable mechanisms) | process only, except the size part of rule 5 for the seed's own files | rule 5 size: `verify/seedkit.py:223-233` |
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
- No project-scope install in v1.0.2. An owner with a mature rule set should read the seed, not install it.
- Threat model: a careful or careless installing agent, not a hostile one. `install-record.json` is unsigned, and
  `check-install` is a screen: an agent that skips it is not stopped.
- `seed/ops/*` and `seed/core.md` are condensed rewrites of the origin files and may have lost nuance;
  `reference-impl/` is the full text.
- `check-install` reads the A2, A3 and prefix properties only when given the snapshot taken BEFORE the install; run
  without it, those three rows are not checked.
- The controls ran on Windows 11 and Python 3.12.7 only. K7 needs permission to create a link and prints `UNDT` when it
  cannot; that is not a pass.
