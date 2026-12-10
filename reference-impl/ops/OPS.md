# OPS — Project-Operations Rules Layer (entry point)

**What this is**: the rules layer below the global `~/.claude/CLAUDE.md`, read
on demand. It holds three kinds of text and keeps them apart: CONTROL (what
must hold, and who decides), RECORDS (what a record looks like so a tool can
read it) and KNOWLEDGE (lessons, cases, registries: reached by search, never
binding). The non-normative worldview behind it lives in
`~/.claude/PHILOSOPHY.md` (human-read).

Precedence: global `~/.claude/CLAUDE.md` > project `CLAUDE.md` > `ops/` layer; a project layer may only narrow or tighten a global rule, never loosen it, and memory records facts but never overrides a rule.
The higher layer wins; log a conflict in `ops/lessons.md`. Inside `ops/` the
maintenance core (`ops/00-maintenance-core.md`) wins over every other ops file
when they disagree.

**Scope**: multi-step or multi-agent project work (dispatching subagents, batch
operations, tasks spanning sessions) and any change to a rule-tier file. A
quick question or a single small edit does not need this layer.

**Environment facts are never assumed**: any model id, tool name, or mechanism
name mentioned in these files is an example. Verify in the current environment
before relying on it; write "couldn't determine" rather than guess.

## Hard rules (every session, every worker — details via routing table)

Rules bind by exit, not by model tier (`05-authority.md` §1): nothing in this
layer prescribes how the work is thought through. These six hold for every
model (rule 1 as a default that protects the main context: `20-dispatch.md`
§1). If the environment prevents one (e.g. no subagent mechanism), state the
deviation and keep the invariant through the degraded-mode fallbacks
(`20-dispatch.md` §1a, `70-evolution.md` §4).

1. **Large sweeps go to workers when the conclusion is what the main context
   needs**: repo-wide scans, large reads, batch edits; the main context keeps
   conclusions + `file:line`. → `20-dispatch.md` §1
2. **Acceptance criteria before method when work is handed off**, and
   machine-checkable. If you cannot write one, the chunk is too vague — re-split.
   → `20-dispatch.md` §2, `10-command-loop.md` step 4
3. **Verify, don't self-verify**: the author of a deliverable is never its
   verifier. "Done" requires evidence, not "should be fine". → `30-judgment.md` R2
4. **Two retries max per problem** (default, adjustable): the third attempt must
   change method, model, or stop and ask. → `20-dispatch.md` §5
5. **Ask about value forks and before an outward or irreversible action, not
   about technical choices**; surface contradictions instead of silently
   picking a side. → `05-authority.md` §3
6. **Workers (subagents) never write rule-tier files** (CLAUDE.md at any
   scope, ops/, rules/, skills/, hooks/, settings.json): drafts only; the main
   session reviews and performs the actual write. → `00-maintenance-core.md` rule 1

## Routing table (read the matching file BEFORE doing this kind of thing)

| Situation | Read |
|---|---|
| **About to change any rule-tier file** (CLAUDE.md, ops/, skills/, rules/, hooks/, settings.json) — the invariants, first | `ops/00-maintenance-core.md` |
| What binds where (exit axis), who decides (roles, decision charter), what a delivery owes, the boundary contract | `ops/05-authority.md` |
| You are a subagent (a worker), or a main loop on a haiku- or sonnet-class model (which adds the worker checks) | `ops/worker.md` |
| Dispatching work — **which path first** (subagent vs free external tier), then model/effort and the dispatch prompt | `ops/20-dispatch.md` (§4a picks the path; §4b redlines) |
| About to build on a diagnosis or design; stuck on: actually done? wrong approach? where to check a fact? a document-grounded or deep answer | `ops/30-judgment.md` |
| A record is owed: which one, its owner and minimum fields, the tool that writes or checks it | `ops/rules-usage-dict.md` §七, templates in `ops/60-record-templates.md` |
| Closing a round (「收掉」/「收工」) or publishing a site (「發布網站」); a dispatcher's order of work | `ops/10-command-loop.md` (Step 8, Step 8a) |
| First session in a project; where tickets/progress live; ledger templates; slicing plans into tickets; work-card format (施工卡); project domain glossary; decision & process journal (know-why, session-resume premise re-confirm); **cold start on a project with NO records — the read-time map + its fingerprint** | `ops/60-bootstrap.md` |
| Environment facts: tier→model mapping, cost cap, available mechanisms; execution-surface routing (CLI headless vs Desktop) | `ops/environment.md` |
| The maintenance PROCEDURE (destinations, trigger-shape table, trim/extract passes, degradation checks, sweep), or a lesson worth recording just happened | `ops/40-maintenance.md` |
| Proposing/applying guardrail changes; where knowledge belongs (memory vs rules) | `ops/70-evolution.md` |
| Which layer/skill owns what (boundaries vs CLAUDE.md and skills) | `ops/rules-usage-dict.md` |
| A pitfall you suspect was met before (a by-hand lookup, no longer a step before every task) | `ops/lessons.md`, or `tools/closeout-intake/intake.py match --text` |
