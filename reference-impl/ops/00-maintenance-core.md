# Maintenance core — what never relaxes when the rules layer itself changes

Read BEFORE any change to a rule-tier file (`CLAUDE.md` at any scope, `ops/`,
`skills/`, `rules/`, `hooks/`, `settings.json`). Inside `ops/` this file wins
when files disagree (`OPS.md` precedence). `enforced-by:` names the carrier;
`prose` = nothing carries it yet.

1. **Tiering.** 🔴 `CLAUDE.md` (any scope), `settings.json`, `hooks/`,
   identity files: diff + one-line user confirmation. 🟡 `ops/*`, `skills/`,
   `rules/`, the two dicts: main session edits, then audits. 🟢 tickets,
   drafts, lessons, memory. ⛔ A subagent or worker never writes 🔴/🟡: drafts
   only. A change set in the class of `rules/review-before-main.md` merges to
   `main` only after a non-author review on its branch (prose-only commits ask for none). enforced-by: `OPS.md`
   hard rule 6 (prose); `tools/git-hooks/check_review_trailer.py` (WARN).
2. **A change is two records, never a third log.** Event = the commit message
   (trigger / before→after / result evidence / rollback; paths read off
   `git show --stat`). Standing reason = ONE `rule-registry.md` entry, replaced
   on change. enforced-by: `tools/entry-schema-lint` ES-5.
3. **One rule, one file; indexes move in the same commit.** A second site
   points, never restates. Add/rename/remove a skill, section or convention →
   `skill-trigger-dict.md`, `rules-usage-dict.md`, `OPS.md` routing updated in
   the SAME commit, enumerated by grep. enforced-by: ops-health checks 4, 10.
4. **Enforcement goes where the trigger fires — by shape, not importance.**
   Tool call with inspectable input → PreToolUse hook (deny beats warn);
   task-shaped judgement → global `CLAUDE.md` (under cap) or `rules/`; a file
   class a glob names → path-scoped `rules/*.md`; prior-investigation detail →
   lessons; an omission → gate the substitute / make the absence greppable /
   end-of-action gate. A mid-action danger carried only by prose is an inert
   fold (L-011, L-039). Table: `40-maintenance.md` §2a. enforced-by: prose.
5. **Birth budgets, and ONE population budget per always-loaded layer.** A
   member is born inside its layer's total; over cap = EXTRACT to an on-demand
   home — never compress a rule, never raise a cap without a failed extract
   pass. Values live only in `hooks/ops_health_nudge.py`; unit and value drift
   are two checks. Measure: `tools/context-budget/preload.py`. enforced-by:
   ops-health 2/5/6/7/8/23/24/25; sweep 7/7b (AP-69).
6. **Archive, never delete; git is the backup.** Retired content moves to
   `archive/<date>-<theme>/` with a note; anything someone may need to FIND
   stays tracked; tracked-but-ignored = rule defect, never `git add -f`.
   Exception: an IGNORED path in a deletable class may go to the Recycle Bin, and
   only on the user's per-category approval given in that same session; an
   approval covers that occasion, never a standing grant. Unattended work may
   compute a reclaim plan and remind, never remove ("the class key says it is
   regenerable" is not consent: keys are partly model-assigned).
   Standing exception (user 2026-11-26, CLAUDE.md «Cleaning up», sheet N1): a
   regenerable output whose rebuild command is recorded beside it, or a cache or
   downloaded weights that no tracked file or config references, is deleted
   without a per-occasion approval; the close-out names that evidence. A class
   key alone still proves neither. The guards below are unchanged.
   enforced-by: sweep check 28; `hooks/dangerous_command_guard.py`;
   `tools/asset-protection/recycle.ps1 -Approval` (refuses without a fresh,
   verified user ledger row).
7. **Removal is a change with consumers.** Retiring, moving or renaming any
   asset (file, hook, check number, telemetry file, data root) ends with a
   referrer sweep over the tree AND the carriers that copy or watch it (mirror
   excludes, bundle lists, HMI registry, test fixtures, `Live-reads:` lines),
   every hit rewritten or retired in the same commit; a check or constant that
   COUNTED the asset is re-derived, not patched. Origin:
   `references/maintenance-cases.md` §core-7.
   enforced-by: `hooks/asset_removal_guard.py` (PreToolUse: notice
   on tracked, deny on human-authored); ops-health check 15 (after).
8. **An inherited number is re-measured before it binds.** A cap, count or
   threshold taken from a handoff, record or earlier round is measured on the
   live tree before a mechanism carries it (origin:
   `references/maintenance-cases.md` §core-8). enforced-by: prose; `60-bootstrap.md` §G.
9. **A mechanism is extensible without silent failure** (PH-11): closed object
   classes with `undetermined`, an extension clause in its own text, a
   RECURRING proof-of-life, a failing verdict that prints the repair site.
   The shared verdict classes these close over: `references/gate-design.md`
   "Verdict classes". enforced-by: sweep 31, 33; `hooks/golive_check.py`.

Procedure: `40-maintenance.md` §2–§5. Guardrail proposals: `70-evolution.md`.
Standing reason for every number: `rule-registry.md`.
