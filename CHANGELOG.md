# Changelog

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
