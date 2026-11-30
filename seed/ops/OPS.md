# OPS: rules for multi-step and delegated work (seed edition)

A rules layer, read at the start of project work so that already-solved situations are not
improvised again. Scope: work with several steps, work handed to another agent, work that
spans sessions. A quick question or one small edit does not need this layer.

Precedence: the owner's `CLAUDE.md` > `../core.md` > this folder. Inside this folder,
`00-maintenance-core.md` wins when files disagree.

Nothing here is enforced by a program: the seed ships no hooks. Each rule holds because the
agent reads it. `../GROW.md` says when a rule has earned a mechanical guard.

## Hard rules (every session, every delegated agent)

1. **The coordinator does no fieldwork.** Wide scans, large reads and batch edits go to a
   delegated agent when one is available; the coordinating context receives conclusions with
   `file:line` references. With no delegation mechanism, split the same duties into two passes
   and say so. Exceptions (the coordinator does it itself): one file under about 50 lines, an
   urgent fix, or a piece that already failed twice with a worker. Detail: `20-dispatch.md` §1.
2. **Acceptance before method.** Write how the result will be checked, in a form a command or
   a direct look can settle, before choosing how to do it. If no check can be written, the
   piece is too vague: split it again. Detail: `10-command-loop.md` step 4.
3. **The author is never the verifier.** "Done" needs evidence from a check the author did not
   write for themselves alone. Detail: `30-judgment.md` R2.
4. **Two retries per problem.** The third attempt changes method or model, or stops and asks.
5. **Ask about values, not techniques,** and surface a contradiction instead of silently
   picking a side. Detail: `30-judgment.md` R3.
6. **A delegated agent never writes rule files** (any `CLAUDE.md`, this folder, settings). It
   drafts; the main session reviews and writes.

## Routing table (read the matching file before doing that kind of thing)

| Situation | Read |
|---|---|
| About to change or add a rule file | `00-maintenance-core.md` |
| Handling any non-trivial instruction (start here) | `10-command-loop.md` |
| Handing work to another agent, or judging what came back | `20-dispatch.md` |
| Stuck on: is it done, should I ask, is the approach wrong, where to check a fact | `30-judgment.md` |
| First install, upgrade, or a conflict with the owner's existing rules | `../SETUP-AND-UPGRADE.md` |
| The owner wants to adjust how the agent works with them | `../PERSONALIZE.md` |
| A rule keeps being broken, or the same correction keeps recurring | `../GROW.md` |
