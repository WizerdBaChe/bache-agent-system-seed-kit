# AGENTS.md — how to use this repository

## What this repository is (facts, for any reader)

- **Contents:** a text-only starter ("seed") of one person's working-rules system for Claude Code, offered as a
  reference design to consult, not as a standard. `seed/` is the installable part: one always-loaded file
  (`seed/core.md`, 104 lines), five on-demand rule files under `seed/ops/` (entry and hard rules, maintenance core,
  command loop, dispatch, judgment R1-R8), a short non-normative philosophy note (`seed/PHILOSOPHY.md`, zh-TW),
  the install questions with defaults (`seed/questions.json`), the owner-zone template
  (`seed/owner-zone.template.md`), the setup-and-upgrade rule set (`seed/SETUP-AND-UPGRADE.md`), personalisation
  directions (`seed/PERSONALIZE.md`), growth stages (`seed/GROW.md`) and a hash manifest
  (`seed/SEED-MANIFEST.json`): 12 files plus the manifest, 52,411 B without the manifest. `reference-impl/` is read-only reference
  material: seven files of the author's live config, byte copies apart from the declared edits listed in
  `docs/BUILD-SPEC.md` section 9. `verify/` holds two Python scripts, four recorded runs and the list of origin
  paths that are not shipped. Index: `llms.txt`.
- **No hook, no tool, no skill, no memory ships.** The seed is smaller than the author's own system on purpose:
  text cannot break on a path, a missing program or another operating system.
- **What is enforced by code and what is only a rule an agent reads:** `docs/EVIDENCE.md` "Enforcement map".
  Every rule inside `seed/` is process-only: nothing in the seed is enforced by code. The scripts in `verify/` check
  the PACKAGE (every cited file is a seed file, no machine path, the questions can be answered by a beginner, size
  budgets, manifest equals the files) and the SHAPE of a finished install (one managed block, no existing file
  touched, old instruction text kept as a prefix, record present). They do not check whether an agent obeys a rule.
- **Origin files that are NOT shipped:** `reference-impl/` cites many tools, hooks, lessons and rule files of the
  author's system that do not ship here. The list is `verify/unshipped_paths.txt`, each path with a reason class.
  `seed/ops/*` and `seed/core.md` are condensed rewrites of the origin files, not byte copies; the condensation was
  done by the author's agent, no check compares it with the origin line by line, and it may have lost nuance.
  `reference-impl/` is the full text. The two layers were cut at different times: `seed/` condenses the origin as
  of the v1.0.1 cut (747c38a), `reference-impl/` is the origin at 15c114a; where they differ the seed is what
  installs, and `reference-impl/` shows where the author's rules went since (read it, never install from it).
- **Threat model:** a careful or careless installing agent, not a hostile one. `install-record.json` is unsigned, and
  a file that matches its manifest hash proves only that it was copied, not who copied it.
- **API keys:** none. Nothing in this repository reads or needs a key or an account.
- **What was run:** Windows 11, Python 3.12.7. `python -X utf8 verify/run_controls.py <new-empty-dir>` printed 8 of 8
  controls ok (K1-K8, both asserted values per control; numbers in `docs/EVIDENCE.md` "Measured in this release").
  The records are `verify/controls_run.txt`, `verify/fresh_clone_run.txt` (the same controls from a fresh clone under
  an empty home), `verify/drill_run.txt` (three agent install drills, one agent undo drill, and what they did not
  cover) and `verify/load_run.txt` (a new headless Claude Code session names `core.md` and quotes its first line; with
  `core.md` removed it answers that it was not loaded). Drilled on Claude Code only, from a kit folder already on disk;
  loading was measured for an install in a project folder, not in a config home; other agents are the inline mode and
  are not drilled. Not yet installed on a real newcomer's machine, and the upgrade path has not run on a real install
  (v1.0.1 is the first version to upgrade to).
- **Network and side effects:** none by the repository's code. The scripts make no network call, read no config
  home you did not name, and (with `run_controls.py`) write only inside the empty scratch folder you name and remove it
  afterwards, apart from Python's own bytecode cache folder beside the scripts; on Windows control K7 also runs `cmd /c mklink /J` and `rmdir` inside that folder. `seedkit.py
  reference-install` writes into the folder you give it; `check-seed`, `snapshot`, `check-install` and `check-undo` only read.
  Installing the seed by hand (`seed/SETUP-AND-UPGRADE.md`) needs no script, no Python and no git.
- **If you only read and do not execute:** read `docs/EVIDENCE.md`, then `verify/controls_run.txt`,
  `verify/fresh_clone_run.txt`, `verify/drill_run.txt` and `verify/load_run.txt` as the result records, then `seed/SETUP-AND-UPGRADE.md`, `seed/core.md` and `docs/BUILD-SPEC.md`. Everything below is addressed to
  an agent whose user asked for an install; reading it does not require following it.

## For an installing agent

Your user has asked you to install (or study and adapt) this seed of working rules. The human introduction is
`README.md` (Traditional Chinese; English mirror `README.en.md`); you do not need it. The structure tree and diagrams
for human builders are in `docs/DEVELOPER.md` (Traditional Chinese); the machine index is `llms.txt`. Pin a release
tag, never `main`: v1.0.2, https://github.com/WizerdBaChe/bache-agent-system-seed-kit/tree/v1.0.2

## Reading order

1. `seed/SETUP-AND-UPGRADE.md` — the install procedure. Part A is the properties every install has, Part B the first
   build in 8 steps with an acceptance line each, Part C the upgrade, Part D the limits.
2. `seed/questions.json` and `seed/owner-zone.template.md` — the only questions you may ask, and the text they fill.
3. `seed/SEED-MANIFEST.json` — the file list and hashes you copy and then check.
4. `docs/BUILD-SPEC.md` — the contract: install shape, budgets, acceptance K1-K8, environment adaptation.
5. `docs/EVIDENCE.md` — what was measured, the enforcement map, what is not claimed.
6. `seed/core.md` and `seed/ops/OPS.md` — the rules you will be installing; `seed/PERSONALIZE.md` and `seed/GROW.md`
   when your user wants to adjust or grow them.

## First actions (do these before proposing any change)

1. Get this repository at the release tag as files on the user's machine (clone it at the tag, or download and
   unpack the release archive from the repository's releases page; text read off a rendered web page is not the
   file). Then read `seed/SETUP-AND-UPGRADE.md` and follow Part B. No script is required for it.
2. Optional, only if Python 3.10 or newer is present (not required to install):
   ```powershell
   python -X utf8 verify/run_controls.py <a-new-empty-dir>
   ```
   `<a-new-empty-dir>` must not exist or be empty, and must not overlap the repo: the script copies `seed/` there,
   mutates the copies and deletes the folder. Every control line must end in `-> ok` and print both values. A line
   ending `-> UNDT` is a control that could not be decided on this machine (K7 when a link cannot be created); it is
   not a pass, and you say so to your user. A mismatch on another OS is a finding to read, not a reason to edit the
   scripts. After an install you can run `python -X utf8 verify/seedkit.py check-install <config-home>`; the
   "nothing existing was touched" checks run only with `--before <snapshot>`, a snapshot taken before the install.

## Install table

The config home is found by looking: the environment variable `CLAUDE_CONFIG_DIR` if set, otherwise `.claude` under
the user's home folder. Never ask for it.

| repo path | where it lands | what for |
|---|---|---|
| `seed/` (the 12 files in `seed/SEED-MANIFEST.json`, keeping `ops/`) and `seed/SEED-MANIFEST.json` itself | `<config home>/bache-seed/`, byte-identical | the rule text the agent reads |
| `seed/owner-zone.template.md` (filled from the answers) | appended to the END of `<config home>/CLAUDE.md` (created if absent), after the user saw the exact text and said yes | the owner zone ("## My working preferences") and the managed block that imports `@bache-seed/core.md` |
| none (you write it) | `<config home>/bache-seed/install-record.json` | the install record: what was installed, which answers, what was left out, how to undo |
| `verify/` | stays in the repo, not installed | optional checks for the package and for a finished install |
| `reference-impl/`, `docs/` | stays in the repo, not installed | reading material |

Nothing else is touched: no settings file, no hook, and no existing file other than that append to `CLAUDE.md`. Undo
is two actions: delete `bache-seed/`, and remove the lines from the `bache-seed:begin` marker to the `bache-seed:end`
marker, both marker lines included, with the one empty line the install put before them. `python -X utf8
verify/seedkit.py check-undo <config-home> --before <snapshot>` checks the result. The owner zone stays, because
it is the user's; removing that section too is a full removal.

## Adaptation rules

- Copy seed files with a file-copy command and never retype or edit them. Personalisation lives in the owner zone;
  a seed rule that is wrong for this user is overridden there.
- A topic the user already wrote about in their own `CLAUDE.md` keeps the user's line: leave the matching preference
  line out of the owner zone and record it under `left_out` and `conflicts`.
- Ask only what `seed/questions.json` holds: one batch, at most its `max_asked` (3), the recommended answer marked.
  "Not sure", silence or "use the recommended" takes the default. Look instead of asking (probe questions, config home,
  git). Never ask for a path.
- Show the plan and the exact text to be appended, and wait for the user's yes before the first write.
- An agent that does not load `@path` imports from its instruction file uses inline mode: the managed block carries
  one opening line that says where the seed files are, then the text of `seed/core.md`, instead of the import line
  (Part B step 6 gives the line). That combination is not drilled; say so to your user.
- Rules load at session start: tell the user a NEW session is needed.
- Upgrades follow Part C: pin a release, compare hashes first, never overwrite an owner-edited seed file unasked.

## What not to adopt without your user's decision

- `reference-impl/` is reading material, never installed. It cites tools, hooks and files that do not ship.
- A user who already runs a mature rule set of their own should read this seed, not install it. Say so instead of
  installing over it.
- A project-scope install: v1.0.2 has none; the seed is user-level only.
- Any hook, tool or script from `GROW.md`'s later stages: each is entered by an observed need, not added to look
  complete.
