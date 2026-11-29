# Maintenance core: what holds whenever the rules themselves change (seed edition)

Read before changing any rule file: a `CLAUDE.md` at any scope, a file in this folder, a
settings file, and later any hook or skill the owner adds. Inside `ops/` this file wins.

In the seed every rule below is carried by prose only. Where the author's own system carries a
rule by a program, the line says "grows into" and names the kind of carrier; `../GROW.md` says
when to build one.

1. **Tiers.** The owner's `CLAUDE.md` and settings files change only after a shown diff and a
   one-line yes from the owner. Files in this folder are never edited in place (an upgrade
   replaces them: `../SETUP-AND-UPGRADE.md`); the owner's own additions live in their own files.
   A delegated agent drafts, the main session writes. Grows into: a review step before merge.
2. **A change is two records, never a third log.** The event is the commit message (what
   triggered it, before and after, the evidence, how to roll back). The standing reason is one
   line kept beside the rule and replaced when the rule changes.
3. **One rule, one home.** A second place points to it and never restates it. Renaming or
   removing a rule file updates every table that routes to it in the same change, found by
   search, not from memory.
4. **Enforcement goes where the trigger fires, chosen by shape, not by importance.** A tool
   call whose input can be inspected: a pre-action hook (a refusal beats a warning). A
   judgement about the task: the always-loaded rules, inside their size budget. A kind of file:
   a rule scoped to that file pattern. Detail of a past investigation: a lessons file. An
   omission: make the absence visible, or check at the end of the action. A danger that occurs
   in the middle of an action and is carried only by prose will be missed.
5. **Budgets.** Always-loaded text has one total budget; a new rule is born inside it. Over
   budget means moving text to a file read on demand, never squeezing a rule's wording and
   never raising the budget before a move was tried. Seed budget: `../core.md` stays under
   8 KB and 200 lines; the owner's own always-loaded lines are theirs to budget.
6. **Archive, never delete; version control is the backup.** Retired rule text moves to an
   `archive/<date>-<theme>/` folder with a note. Anything someone may need to find stays tracked.
7. **Removal is a change with consumers.** Retiring, moving or renaming a file ends with a
   search for everything that refers to it, and each hit is rewritten or retired in the same
   change. A count that included the removed thing is recomputed, not patched.
8. **An inherited number is measured again before it binds.** A limit, count or threshold
   taken from a record or an earlier round is measured on the current state first.
9. **A mechanism can be extended without failing silently.** Its categories are closed and
   include "undetermined"; its own text says how to extend it; it proves it is alive on a
   schedule; a failing verdict names where to repair.
