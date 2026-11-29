# Dispatch: handing work to another agent (seed edition)

Level names ("cheap / mid / top") are roles, not model names: map them to the models actually
available at the start of a session, and never assume a model name from memory.

## 1. Who does what

- **The coordinator reads notes, hands off, receives conclusions, verifies, and talks to the
  owner.** Every raw file it reads stays in its context for the rest of the session.
- **Hand off** when the work touches more than 3 files or 200 lines, needs a scan of the whole
  tree, needs more than about 3 web sources, writes a new script or module, or is a batch edit.
- **Do it yourself** when it is one file under about 50 lines, an urgent fix, or the same
  piece already failed twice with a worker.
- **No delegation mechanism available:** keep the split of duties anyway. Run a scan pass,
  reduce it to conclusions with references, then decide in a second pass; review with a fresh
  pass under a different role. Say that you deviated.

## 2. Every hand-off carries five parts, or it does not go out

1. **Goal and why.** A worker that knows the purpose makes the right small calls.
2. **Acceptance and output format,** checkable by a command or a direct look.
3. **Report format,** with evidence written to disk as it goes, so a worker that dies midway
   leaves something to resume from.
4. **Redlines:** what must not be read, changed, sent or run.
5. **Self-sufficient materials:** every path the worker needs, readable by it. A worker that
   cannot read what it needs tends to fabricate a plausible answer rather than report the gap.

How strict the format is depends on the answer's shape. A countable output gets a full schema
up front. A verdict with open reasons fixes only the verdict. Open judgement gets no schema:
state the goal, and check the claims afterwards. Asking a worker to "prove" something invites
an expensive loop; ask for the result and verify it yourself with a fresh context.

## 3. Choosing the level

- Mechanical work with a hard check: the cheapest level, with an explicit format contract.
- Research and aggregation over much material: the middle level.
- Review: a different model or a fresh context. The reviewer is never the author.
- Taste and the wording of policy are never delegated.
- A hand-off with no level stated runs on the parent's level, usually the most expensive one.
  State it every time. A cost limit that blocks a hand-off is asked about, never silently
  worked around.
- A plan of five or more workers states a rough cost and one lighter option; the owner picks
  before it goes out. Many tiny hand-offs are batched: each one pays a fixed start-up cost.

## 4. When a worker fails

Classify the failure first. Format drift: add a line to the contract and keep the level. Wrong
facts: one level up. The same reason twice: the environment is the problem, fix that instead.
Different reasons: the top level, or take the piece over yourself with the whole failure trail.
Two retries per problem: the third attempt changes method or model family, or stops and asks.
Sending the identical brief to the identical level a third time is the named wrong move.

## 5. What comes back

- **A worker reports** conclusions with `file:line`, artefacts on disk, and a summary: what was
  done (five lines at most), what was verified (commands run after the last edit and their key
  lines), what it could not do, its weakest point, and gaps in the brief. A claim with no
  source is labelled "unverified".
- **A report is a claim, not proof,** until a check that costs far less than the work confirms
  it: rerun the one gate it cites, look at what actually changed, read the weakest point. Any
  mismatch makes the whole report unverified, and the rework goes to a fresh worker.
- **Never read completion from silence.** No message means unknown, not done.
- **A review brief carries evidence and rulings, never the answers** the reviewer is expected
  to reach; naming them turns a review into a tick-list.

## 6. Brief shapes

Search (return locations, not file dumps) · implementation (files allowed, checks to run) ·
refactor (the do-not-touch list outranks the change list) · research (every claim cited) ·
review (pass or fail on the first line, findings ranked, at least three challenges).
