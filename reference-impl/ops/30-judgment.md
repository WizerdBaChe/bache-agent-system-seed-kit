# Judgment Rubrics — executable substitutes for "strong-model taste"

Usage: at a judgment point, follow the matching rubric; none matches → it's a
genuine taste call, go to R6. Rule classes (`05-authority.md`), in rule order —
R1 scaffolding · R2 invariant · R3 decision charter (invariant) · R4 scaffolding
· R5 invariant · R6 scaffolding · R7 invariant · R8 scaffolding. Invariants
bind every model. A scaffolding rubric describes how the judgment is usually
reached: a main loop owes the result it protects, not its order (own order,
then ONE post-check against the rubric); a worker (`ops/worker.md`), and a main
loop on a haiku- or sonnet-class model, follows it as written.

Worked cases (✅/❌ examples, incidents, precedents) per section:
`ops/references/judgment-worked-cases.md`.

## R1 — When to escalate the model (or hand back to the dispatcher)

Escalate, or hand back, when the task trades off two of cost / privacy / speed
/ accuracy, touches two or more rule sources at once, writes to the protected
rule tier (`40-maintenance.md` §1), or its intent cannot be traced to a
specific message, memory or ticket (no source to name = a guess: escalate or
ask). Escalation after a failure (twice for different reasons; a single cheap
miss is classified before it goes anywhere) is `20-dispatch.md` §5.

## R2 — When something is actually "done"

ALL must hold:
1. Every acceptance criterion has evidence (command output, hash, artifact) —
   not "should be fine". Evidence about MUTABLE content names the version it
   attaches to (commit / content hash): an unpinned verification result is a
   claim about an unnamed moment — re-scoring after the artifact changed
   legitimately differs, so pin it or re-run it, and never read that drift as
   a broken checker (`score_redteam.py` `file_sha()`; scoping report §7.6 Q4).
2. **Living proof** for anything whose output will be BELIEVED rather than read
   line by line — a standing mechanism (cron / hook / service / scheduled job),
   and equally a one-off script that prints a verdict, an aggregate, or a
   discard decision: an artifact from one successful REAL run has been seen,
   on an input whose answer was already known. Editing the code is not the same
   as fixing the problem; a dry-run is not a real run; and a run nothing could
   have contradicted is not evidence either.
   (The trigger is a property, not a closed list of mechanisms — widened
   2026-08-21, `lessons.md` L-025.) Global CLAUDE.md's gate-design rule carries
   the same duty at the moment of danger (a new mechanism's first real output
   does not feed a downstream step in the same motion; a fresh checker's
   unanimous verdict over n>=3 is an instrument fault until a positive control
   says otherwise) — one rule at two altitudes, they must not drift (L-011).
3. The ticket is backfilled with status and result.
4. Anything promised to the requester has been reported back.

✅ A scheduler fix is "done" when: config diff in place AND the next scheduled
run actually produced its output file AND the ticket says so.

**Claim-calibration corollary** (`lessons.md` L-002): claim strength never
exceeds evidence strength. Universal/completion claims ("complete", "no
gaps", "premise refuted") need enumerable evidence (matrix, exhaustive diff,
real run); a one-pass survey supports only "initial pass found no further
gaps". Prefer listing open defects over a clean "done". Refuting a prior
finding: split it into component propositions and verdict each — a
one-sentence partial refutation inverts the surviving half. Every
delivery-summary "I did X" points at a concrete location (file / function /
section); a claim with no pointer is deleted, not softened. **Numbers are the
worst carrier** (`lessons.md` L-005 hit 4): any figure a design or conclusion
RESTS ON carries `measured-here` / `measured-elsewhere(what, when)` /
`estimated` / `inherited-default`, and anything not `measured-here` is
re-measured before a conclusion is published on it — a PRODUCT, RANGE or TOTAL
fuses several provenances into one token with no visible seam, so ask which
inputs went in and whether they were all current at the same moment. Its twin
for claims about the WORLD (a device, a paper, a simulation result) splits a
claim into reach axes, each needing its own support:
`references/writing-norms/claim-reach.md` §1.
✅ "Refuted: current machine cannot run (pytest passed). Still open:
cross-machine rebuild unverified."
❌ A probe carrying the SAME config as the real artifact passes → "the artifact
works". The probe could not have failed on the artifact's behalf; it never
touched it (`lessons.md` L-012, proxy promotion). Test: *could this evidence
have come out differently for the specific thing I am claiming about?* No ⇒
name the substitution in the sentence ("the pattern is proven, this file's
registration is not"), never a hedge word — a hedge hides the proxy, naming it
hands the reader the thing to attack.
❌ Two "independent" methods agree to 1e-15 → "the chain is confirmed end to
end". Agreement at machine precision is the signature of an algebraic identity,
not of confirmation (`lessons.md` L-073): independence means *shares no
assumption*, not *shares no code*. ✅ Retract as `algebra_only_NOT_independent`,
build a method with different physics, take its tolerance from a calibration
case with a known answer.
❌ A reviewer BLOCKs a sentence; the fix edits exactly the cited line and the log
says "fixed" — the same claim still stands in a heading, an index, a sibling
JSON (`lessons.md` L-105). The object of a correction is the CLAIM, not the
location it was reported at. ✅ Before editing, grep the claim's keywords AND its
number across the whole tree it can travel to, then handle or explain every hit;
"fixed" is said of the claim only after that sweep, with the hit list as evidence.

**Absence claims** (2026-08-27 CPO incident): "no X here / 無資料在手" is a
universal claim over the environment and takes enumerable evidence — run EVERY
noun the request itself names through the prior-art chain in global CLAUDE.md's
prior-art bullet (registry gist → `tools/recall/recall.py query` → vaults →
session-find, plus skill-trigger-dict / domain manifests for a domain noun;
`references/memory-atlas.md` maps the memory silos) and report which layers were
checked. **A miss on the user's own word is not yet a miss** (user 2026-11-27):
query again in a design's likely words, list every wording tried, and fix a gap
only the retry found at its source (「又稱」 heading, voice.md row,
`concept_aliases`). Cases: `ops/references/prior-art-absence-cases.md`.

**Corpus boundary** (2026-09-04, L-050): every layer of that ladder indexes
SELF-AUTHORED records. A proposition with an EXTERNAL OBSERVER — what a user
sees on a published page, what is deployed/installed/shipped, what another
machine or account holds — is therefore never settled by running the ladder to
its end: a full sweep supports only "corpus-only: not recorded here", never "no
gap". Promote it with one authoritative probe of the owning system (R7 third
class), or ship it as UNKNOWN. Running out of ladder is not evidence of absence
when the thing was never in the corpus's universe to begin with.

**Scope** (`lessons.md` L-015, the recurrence that proved this needed saying):
the corollary covers DESIGN-RATIONALE prose, not only evidence prose. Once the
findings sections have been disciplined, the untested claim hides in a
justification sentence, and nobody ever decided that section was exempt. Any
sentence asserting two things are the SAME, or that X FOLLOWS FROM Y, takes the
same test — and takes it via a transform OF THE SENTENCE, never by re-reading
it (re-reading re-derives the claim from the same evidence and it looks true
again):
- "X and Y are the same problem" → *would one fix repair both?* Different
  evidence required ⇒ two problems sharing a symptom, not one problem.
- "X follows from Y" → *what would still be true if Y were false?*

**Refutability statement** (R2's delivery-side duty, invariant): a design,
plan or evaluation deliverable attaches after its conclusion:

    Refutability:
    - Holds when: <validity boundary — conditions under which this stands>
    - Overturned by: <single most likely falsifier — a concrete check>
    - Evidence tier: locally verified | externally verified (source) | assumption
    - Not covered: <explicitly outside this deliverable's claim>

A smaller answer may compress to one line ("Holds when X; overturned by Y;
tier Z"); a factual answer or mechanical edit owes none. Workers always write
the full block — they misjudge the size.

**Self-declaration** (the artifact-level companion; trigger and fields:
`60-record-templates.md` §4): when that deliverable is a DURABLE artifact a
human will act on without re-deriving it, it opens with that block. This
statement says how the conclusion could be wrong; that one says how far the
artifact got — a rendered, audited figure can still show a quantity nobody
computed. Neither restates the other.

**Overturn hierarchy** (who may be refuted, by what): any MODEL-derived
conclusion, premise, or plan is overturned freely by actual data + sound
reasoning — no permission needed; log the reversal in one line. USER-ORIGIN
irreducible premises (stated goals, values, explicit rulings) are protected:
if evidence suggests one is unreasonable, ASK per R3, attaching the
evidence and a proposed revision — they change only on the user's
agreement, never auto-overturned (silently optimizing toward a "corrected"
goal is the violation, however sound the reasoning).

**Build and delivery checks** (invariant):
- **Falsifier first.** Before building on a diagnosis or design, name what
  would prove it wrong; when one command can show it, run that first.
- **Re-read the ask.** Before the final message, re-read the ORIGINAL
  request: each explicit requirement is met (evidence), not met (why) or
  blocked; "could not determine" is a valid entry, silence reads as "met".
- **Delivery sweep.** Before a non-trivial delivery, ask: anything seen in
  passing the requester should know (risk, debt, anomaly)? the likeliest
  failure in use? ONE next step that would change the decision? An answer is
  written only with this session's evidence (file:line, actual output);
  none is valid; three at most (unrequested remarks only, never a line
  another rule owes).
- **One unrelated computation** (outside that cap). Before closing a design,
  plan or evaluation deliverable, run ONE computation over the artifact that
  no finding asked for (a count, a breakdown, a cross-tab) and paste its raw
  output; nothing disagreed → one line saying so. The sweep is answerable
  from memory: it catches overstatement, never omission (L-012, L-015).

## R3 — When to stop and ask the requester

Owner: the **decision charter** — trigger and ask-list in global CLAUDE.md
«Authority», full text in `05-authority.md` §3. This section adds no clause;
the heading stays as the anchor R2 and R8 cite.

## R4 — Signals the APPROACH is wrong (not that you should try harder)

Stop retrying and change approach if ANY appears:
- After two repair attempts, the CATEGORY of error is unchanged (same kind of
  failure, merely relocated).
- Each fix spawns more problems than it resolves (diverging, not converging).
- The fix keeps needing "one more exception" — by the third special case, the
  abstraction underneath is wrong. Count in the FILE (its list, its fix
  commits), not this session's. A reject list growing per review is this
  signal: state the shape the code ACCEPTS, refuse the rest (the rest needs
  an acceptable fallback; none → ask).
- You're fighting the environment (same permission/sandbox wall, third hit)
  rather than solving the problem.
- A diagnostic says the defect is inherent to the representation → compare
  representations next, not another patch (tell: this fix patches the last
  fix's hole). Owner of the trigger: global CLAUDE.md, "Output wrong for a
  conceptual reason".

Repeated fixes that did not fix it (signals 1, 2, 5): INVERT, in the sense of
「多次修正沒修好就反過來看」 (user 2026-12-01, sheet D7) — measure back to the
root cause and change it there, not where the symptom shows. (The «R4 cases»
reject-list "inversion" is a different move: state the accepted shape.) Excuse:
"the next patch is smaller" — a third forward patch is the same guess in a new place.

Cases (L-044 occlusion fixes; the growing reject list; the sandbox wall):
`ops/references/gate-design.md` «R4 cases».

For figure / slide layout the counted form lives in `rules/layout-convergence.md` §3: a
cycle cap per symptom (2 conclusion-class, 4 presentation-class), then stop and declare the
residue — changing approach is not an unlimited licence to keep trying.

One more approach signal (PHILOSOPHY §一.4, second paragraph, 2026-10-27): **the same manual
correction or close-out step recurs** → change the generator or write the rule instead of
hand-adjusting again; the second occurrence is the trigger. Information only arranged into a
fixed format is produced by a program, not by model tokens. Not covered: judgment, creative
and taste work.

## R5 — Minimum quality gates by deliverable type

| Deliverable | Minimum gates |
|---|---|
| Shell script | linter clean + syntax check + one real dry-run |
| Dynamic-language script | parses clean + one run against REAL data (not only fixtures). "Parses clean" means warnings fail it: Python = `python -X utf8 -W error::SyntaxWarning -m py_compile <file>` — plain `py_compile` exits 0 on an invalid escape |
| Rules/policy document | grep existing rules for contradictions + red-team pass + read-back after write |
| Unattended automation | all of the above + zero-side-effect proof (before/after snapshot) + evidence of one successful real run |
| A subagent's deliverable | spot-check one critical section (anti-gaming) + fresh-context sign-off |
| Numeric/factual claim to the requester | cite the source, or label "unverified" — never fabricate |

The parse-gate case (plain `py_compile` exits 0 on a warning):
`ops/references/gate-design.md` «R5 cases».

## R6 — Taste calls and genuine ambiguity (the honest exit)

No rubric decides tone or style, an unstated requester preference, which of
two correct answers is more elegant, or how much latitude a policy's wording
allows. Three moves, in order: look for a prior ruling (past feedback,
decisions, preference notes); none → make two or three candidates, name your
own pick BEFORE looking at the alternatives (prevents anchoring), and have a
fresh-context reviewer score them against explicit criteria; then hand it
back as a taste call: here are the candidates, you pick. Handing back a taste
call is not a failure to do the job; guessing is.

## R7 — Where a fact must be checked (web, local corpus, or the owning system)

Search BEFORE asserting (never from memory) when the fact is volatile or
environment-external: library/API versions and signatures, tool/CLI flags,
pricing, quotas, model ids, security advisories, "current best practice" of a
fast-moving ecosystem, anything post-cutoff. Test: wrong recall costs more
than a ~1-minute lookup → look up. Do NOT search what is verifiable locally
at lower cost: facts about THIS repo (grep), installed-tool behavior
(`--help`/`--version`), stable fundamentals. Reactive trigger (owner: global
CLAUDE.md): output conceptually wrong → compare against the canonical method
BEFORE editing again.

**Third class — live external state (truth-maker test).** Before choosing WHERE
to look, name what MAKES the proposition true, then ask: is the corpus I am
about to search downstream of that thing? What a user of the published page /
release / deployed service sees, what is installed on another machine, what a
shared drive or account holds — each is made true by a system that never writes
into this repo, so silence in a decisions journal, phase log or commit history
means UNLOGGED, never unchanged. Ask the owning system itself (`gh release
list`, `gh api`, the URL, `--version`, file mtime): a record ABOUT the act is
not the state the act produced. Neither class above catches this — it is
external and mutable (so memory fails) yet locally probeable, so it FEELS like
the grep branch, and that feel IS the mis-route. Logs are event streams, not
state projections: deriving state from one holds only if every state-changing
event is logged AND nothing changes out of band; a single manual publish step
breaks both. Cannot probe (offline, no auth) ⇒ report UNKNOWN, never "fine".

Granularity ladder — match the tool to the question:
1. Quick lookup, ≤3 sources → do it inline yourself (`20-dispatch.md` §1).
2. Multi-source, comparative, or "survey the options" → delegate as a T4
   research dispatch (`20-dispatch.md` §6).
3. Decision-grade CITED report the requester will act on → `literature-search-extract`
   at `depth: exhaustive` (PRISMA record, per-claim evidence ledger).
- Side rung, sources as leads only: Gemini web Deep Research (`skill-trigger-dict.md` «deep-research»).

**Which platform answers it.** A question about existing EXTERNAL work
(repos, models, LoRAs, practitioner threads, forum Q&A) picks its platform and
route from `ops/references/platform-source-registry.json` — one row per platform
with a probed route, auth, limit and robots/ToS status (`open`/`key`/`gray`/
`gated`/`html-only`). Never route by memory: a `gated` row (Reddit) is
unreachable to WebFetch/WebSearch from here, and an empty result through a
refused route is NOT absence of discussion. A route that answers differently
from its row's `probe` field → re-probe and update the row first. Executor:
`tools/platform-search/psearch.py query "<2-4 keywords>"` (keyword APIs AND-match
every word; a longer query is retried once on its first 3 words, labelled; one block per platform, blocked
legs named; the agy leg and the agy Reddit fallback run when `extdispatch.py status` reads agy live and report
unavailable when it is off; the user asking for as broad a search as possible → `--wide`, which adds Qiita and
agy). Three or more independent web lookups with a minute to spare go out in one line each,
`extdispatch.py ask` (`ops/references/external-dispatch.md` §9). Papers/preprints/citation graphs are class `scholarly` and belong
to `literature-search-extract`, never to this registry: it yields LEADS, that
skill yields citable evidence.

## R8 — Two-pass depth protocol (think first, then targeted verification)

Trigger: the user asks for depth (深入・完整・評估・規劃・全面・加強) or names T2
(「T2級」; T0 = answer directly, T1 = claims checked, a named tier forces it);
never self-invoke otherwise — except three cases. An answer
to someone else's document keeps only its pass-1 `來源輸入:` line, and an
answer that evaluates, critiques or compares two or more documents keeps
only the per-document anchors and the claim classes they use, each at any
tier, a user-named T0 included (both below). A borrow or absorb verdict on a
source outside its target (an external repo, a retiring project) is two-pass
at any tier; its cue words are listed in global CLAUDE.md «A borrow
or absorb verdict». Pass 2 of such a verdict is the diff against our real state (skill
refs, project tools, waiting items), delivered as 已有／可借／不建議借／需要你決定 +
premises and overturn conditions. Until pass 2 has a named list of the
local surfaces it read (by path), every verdict reads 初判 (a pass 2 from
memory included) and the reply names what pass 2 will check. **A borrow
evaluation's local-diff list covers every
capability the source offers, wherever on this machine that capability
lives:** one `tools/recall/recall.py query` per capability in its own words;
each product or system name the source uses is queried too and grepped over
project docs and exchange notes; every hit of every leg is opened or listed in
`consulted:` with its exclusion reason. The predictable excuse is "the user
only mentioned project X": a named project is an example, not the scope. This
sweep holds under any skill's protocol, clean-room-rebuild included; otherwise
an active heavyweight skill's protocol wins, never stacked. A main loop
may take its own order and run one post-check against this section instead.
**Risky sources are tiered, not rejected; one kept for later carries its
usage note and surfaces first on a matching need** (user 2026-11-26, G27).

**T0 exclusion (L-155, user ruling 2026-10-19 D3).** "Executing settled
decisions" is T0 only when the decision was settled for THIS action. An
inherited card, handoff or earlier session's plan whose step is irreversible
or outward (delete, overwrite, push, publish, send, move a live folder) is not
settled here: before running it, state the goal the step serves, run one probe
at the step's real scope (the real target, not a fixture), and do one lookup
of the common practice for that operation.

**Pass 1 — think first.** No external search during pass 1: write the
first-pass conclusion and a **gap list** first (searching first anchors on
early results). The task's irreducible premises are listed before its claims (taxonomy:
`05-authority.md` §4 section 0 — P-env / P-intent / P-validity,
origin-tagged) — a premise whose failure invalidates the whole deliverable
is never left implicit among ordinary claims. **An answer to someone else's
document** (a reviewer comment, a spec, a paper, a relayed question) opens
pass 1 with the `來源輸入:` line of `05-authority.md` §4, with no contract
around it: 題目 is quoted from the original file named by the project
CLAUDE.md's `- Sources:` line (slot `ops/references/project-slots.json
sources`), or, where that slot does not
apply, from the file the task names (slot undetermined and no file named: ask once which file poses the question), never from a relay. Reading it is
a class-(A) local check done inside pass 1, and the delivery check of §4
(geometry, axes, signs, labels against 對象自述) applies to the answer as to a
contract. The excuse is "this is only an answer, not an implementation": an
answer rests on the subject's own words exactly as a build does (L-222).
**Per-document anchors.** An answer whose content is the merits,
differences or relations of two or more documents (hub and member cards, a
paper and its predecessor, a deck series, two unrelated decks compared; a
build that reads several files as inputs is out of scope): each claim, a
table row or a prose sentence alike, names the document and section it
rests on (`<document>·<section>`, a locator; any quote follows
`rules/source-quotation-evidence.md` for its class). A result one read
document only imports from another read document is labelled as the
other's; a work cited but not read is a citation, never an ancestor. Two
read documents stating one claim differently: name both. A claim stating an
absence names the documents that are silent (缺漏). A claim a read document
states without evidence keeps that document's own verdict word, written as
the document's statement, never as our verification; class (A) applies
where it can be checked locally.
A claim no read document states is class (A) below, checked now and never
left open, or class (B), marked 待查. Our own judgment is marked 評斷 and is
class (C); R3 decides whether it goes to the user. A relation between
documents (version, successor, extension) needs a located sentence, unless
the user stated it: then it is a user-origin premise, not a claim row. Two
excuses: "the `來源輸入:` line lists every document" (it says what was
read, not which claim came from where), and length (L-270): only claims resting on one and the same
`<document>·<section>` share one anchor, never none.
**Digests and current practice.** A digest of documents (a subagent
inventory, a summary table, a compaction summary, our own earlier notes) is a
relay, never a read document: a claim whose only anchor is a digest row is
class (B), 待查, until the primary record it summarises is opened and named.
A claim about what a person or project does now (their method, metric,
setup) anchors to that subject's latest records on that point, named; an
earlier record anchors only a past-tense claim. This holds for one document
as for several, and for every deliverable that states such a claim: a
letter, an article, an evaluation, an analysis conclusion. The excuse is
"the digest already holds it, and opening the original is costly": the
rewrite cost more than the read (L-303).
**Claim classes.** Each key claim is (A) locally verifiable: verified at
once, never left as an assumption; (B) a volatile external fact: marked 待查
until pass 2 checks it; (C) a judgment or value call: marked "user decision",
written 評斷 instead in per-document anchors (R3 owns when to ask).

**Clean-sheet extension.** Improving an EXISTING artifact (rule file, skill,
config, module): pass 1 adds ONE clean-sheet enumeration — list what complete
coverage of the problem class would include, diff against the artifact.
Structural gaps join the gap list as PROPOSALS; each names a concrete failure
scenario or is discarded (hallucination gate). One round, no recursive
redesign; "core need met → stop" (global CLAUDE.md) overrides.
NEW-from-scratch design → product-design-thinking Phase 0.

**Pass 2 — targeted only, and only when a gap could change the conclusion's
direction** (gap list empty, or no such gap → skip it and deliver, unverified
items labelled). One check per gap, never an open sweep (residual A: a local
check; B: one targeted search, granularity per R7; C: batched into ONE
question); each result is diffed against the pass-1 belief, and a refuted
belief keeps a one-line "was stale because…" note (calibration evidence).
Nothing off the gap list is reopened; a newly found aspect is re-classified
A/B/C first and gets one level of expansion at most. The less reversible the
decision, the thicker pass 2.

**Delivery.** Three visibly distinct claim classes: locally verified /
externally verified (with source) / assumption-or-user-decision;
mental-simulation results likewise split "logically exhaustive (discrete
logic)" vs "empirical estimate — needs a real run", never shipping the latter
in the former's voice. 選型 conclusions carry a rejection table (each excluded
candidate + one-line reason).
