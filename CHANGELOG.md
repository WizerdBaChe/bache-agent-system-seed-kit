# Changelog

## v1.0.2 (2026-12-10)

A reference refresh, no new capability and no change to `seed/`: the 12 seed files are byte-identical to
v1.0.1 (only the version in `seed/SEED-MANIFEST.json` moved).

- `reference-impl/` is rebuilt from the author's live config at origin commit 15c114a (v1.0.1 held 747c38a):
  seven files, 128,787 B (was 132,051 B). The origin changed in all seven since the last cut. The main
  shifts a reader of the reference will see: rules now bind by exit (what lands, what leaves) and no longer by
  model tier, so the relaxation levels are gone from the entry file, the routing table and the judgment file
  (the shipped `reference-impl/PHILOSOPHY.md` still carries tier and relaxation wording, around lines 26-34
  and 214, because the philosophy note was only amended); a worker role file replaced the coach file in the routing
  table; the command loop marks which steps bind and which are a dispatcher's usual order; the judgment file
  moved its worked cases to a reference file; the philosophy note gained a fourteenth belief (node-style:
  pluggable, same-kind replaceable, portable interfaces).
- Declared edit E5 is retired: the origin's `ops/30-judgment.md` no longer names the private folder it removed,
  so nothing is left to edit there. The hit counts of rules R1 (now 0) and R5 (now 1) changed; the table is in
  `docs/BUILD-SPEC.md` section 9.
- `verify/unshipped_paths.txt`: 13 origin paths the refreshed files cite were added (list now 113; the path
  census finds 0 unlisted, the raw-text sweep 100 cited paths: 87 files, 13 folders).
- Known limit, stated here so nobody reads more into the refresh: `seed/core.md` and `seed/ops/*` are condensed
  rewrites and were not re-condensed in this release, so where they differ from the refreshed `reference-impl/`
  the seed is the text that installs and the reference is the author's current wording.
- Upgrading from v1.0.1: no seed file changed; compare hashes as Part C says, and only the manifest version
  differs. The folder name, the marker lines and the record keys are unchanged.

## v1.0.1 (2026-11-30)

Fixes from two outside reads of v1.0.0 (a reader who compared `reference-impl/` with their own
rule set, and a reader's agent that checked `verify/` line by line). No new capability.

- `seed/core.md`: the last section now opens on any rule-file edit ("When changing any rule
  file, or these rules themselves") and sends the agent to `ops/00-maintenance-core.md` from
  there, so a one-line rule change in an ordinary conversation reaches it too; before, only
  the `ops/OPS.md` routing table did, and that file is read for multi-step work only.
- `seed/ops/30-judgment.md`: three conditions the condensation had dropped are back. R5: Python
  parses with `-W error`, because plain `py_compile` exits 0 on an invalid escape (a
  SyntaxWarning from Python 3.12, a DeprecationWarning before it, so the flag names no class). R6: write down your own pick before reading any other ranking (anchoring). R7: an
  empty search is not proof of absence; "there is no X" names every place searched.
- `seed/ops/OPS.md`: hard rule 1 (the coordinator does no fieldwork) now names the exceptions
  `20-dispatch.md` §1 already allowed (one file under about 50 lines, an urgent fix, a piece that
  failed twice with a worker).
- `seed/SETUP-AND-UPGRADE.md` C2: a file that differs from the record only in line endings
  (CRLF) is not an owner edit; the shipped file is copied back over it.
- `verify/`: K1 also reads Markdown links and cites carrying a `#anchor` (the file is checked,
  not the anchor); K2 also catches `=~/x`, `[~/x]`, `$HOME`, `$USERPROFILE`, `%HOME%`,
  `%USERPROFILE%`, `$env:USERPROFILE` and `/mnt/c` with or without a slash after it; K3 requires
  the exact recommended mark on the default option only (a "not recommended" label no longer
  passes), isolates the question-count limit, and has a mutant for every other question check
  (duplicate id, mode, probe text, changes, wording and labels per language, a slot in a line);
  K4 has one mutant per limit; K5 plants a change-log version mismatch; K6 asserts both codes of
  a missing `core.md` and has a mutant for every record check, a missing answer, a second
  owner-zone heading, old bytes not supplied and inline text that differs from `core.md`. New:
  `seedkit.py check-undo` and control K8 (undo as Part A8 writes it, in import and inline mode).
- Measured for the first time: a new Claude Code session loads `core.md` through the import
  line, with a control whose `core.md` was removed (`verify/load_run.txt`); an agent-led undo
  (`verify/drill_run.txt`).
- `LICENSE`: the `.mjs` script under `docs/assets/` is code (MIT), as the `.py` files are.
- Upgrading from v1.0.0: `core.md`, `ops/OPS.md`, `ops/30-judgment.md` and
  `SETUP-AND-UPGRADE.md` changed; follow Part C. The folder name, the marker lines and the
  record keys are unchanged.

## v1.0.0 (2026-11-30)

First release.

- `seed/`: the installable seed, text only. One always-loaded file (`core.md`), five on-demand
  `ops/` files (entry, maintenance core, command loop, dispatch, judgment), a short philosophy
  note, the install questions with defaults (`questions.json`), the owner-zone template,
  `SETUP-AND-UPGRADE.md` (建置與升級守則), `PERSONALIZE.md` and `GROW.md`.
- `reference-impl/`: the author's own working versions of the same rule files, for reading
  only (seven files, declared edits in `docs/BUILD-SPEC.md` section 9).
- `verify/`: seven two-sided controls (`run_controls.py`), an install checker
  (`seedkit.py check-install`), and the recorded runs.
- Intent of this version, for anyone upgrading later: nothing to upgrade from. The seed
  folder name (`bache-seed`), the two marker lines of the managed block and the keys of
  `install-record.json` are the contract later versions keep.
