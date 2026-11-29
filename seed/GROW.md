# Growing a system from the seed

The seed is text only. That is deliberate: text cannot break on a path, a missing program or
another operating system. It is also the seed's limit: a rule the agent merely reads will
sometimes be missed. This file says what to add, and when the evidence says it is time. Add
nothing because it looks complete; each stage below is entered by an observed need.

## The order things are usually worth adding

| Stage | Add | Enter it when you have seen |
|---|---|---|
| 0 | The seed: core rules, the `ops/` files, the owner zone | (you are here) |
| 1 | A lessons file: one dated entry per mistake, with its cause and the fix | the same mistake a second time |
| 2 | A project note per long-running project: status, decisions, the next step | a session that had to rediscover where the work stood |
| 3 | Version control for the config home itself | a rule change you wanted to undo and could not |
| 4 | Rules scoped to a kind of file (loaded only when such a file is touched) | a rule that matters for one file type and costs attention everywhere else |
| 5 | A pre-action guard (a hook) for one rule | a written rule broken twice, where the violation is visible in a tool call's input |
| 6 | A packaged procedure (a skill) | the same multi-step task done by hand three times |
| 7 | A tool or script | fixed-format output being typed out by the model again and again |

## Principles that hold at every stage

- **One rule, one home.** Before writing a rule, search for the one that already says it.
- **Put the rule where its trigger fires** (`ops/00-maintenance-core.md` rule 4). A danger
  that occurs in the middle of an action needs a guard on that action, not another paragraph.
- **A new rule is born inside a budget.** If the always-loaded text is full, something moves
  to a file read on demand before the new rule goes in.
- **A guard may rule only on what it can determine.** Anything else it passes along with a
  note; it does not block on a guess. Before trusting a new guard, feed it one input that
  must be refused and one that must pass, and see both happen.
- **A guard's refusal is the rule working,** not an obstacle to route around. If the refusal
  is wrong, fix the guard, with the input that proves it.
- **Measure before hardening.** Ask how often a guard would fire and what it would have
  stopped. A rare problem with no observed damage becomes a note, not a mechanism: every
  guard also costs time and can itself fail.
- **Archive, never delete.** A retired rule moves to an archive folder with the reason.
- **Keep the why.** A rule keeps one line saying what happened that made it necessary. A rule
  with no remembered reason cannot be safely changed or removed.
- **The owner's files stay the owner's.** Your additions go in your own files beside the seed
  folder, never inside it: an upgrade replaces the seed folder's files
  (`SETUP-AND-UPGRADE.md` Part C).

## A lessons file, the first thing most owners add

One file, newest entry first. Each entry: the date; what happened in one sentence; the cause
(the mechanism, not "I was careless"); what was changed so it cannot recur the same way; and
where that change lives. When an entry repeats, do not add a third entry: the second
recurrence means the fix was in the wrong place (`ops/30-judgment.md` R4).

## What the seed leaves out

The kit's public repository carries the author's own full versions of these rule files as
reference reading. They come from a system of more than a hundred tools and guards that grew
on one machine over months, and they cite many of them. They are an example of where one such system went, not a target: a system grown from
your own corrections will fit you better than one copied from someone else's.
