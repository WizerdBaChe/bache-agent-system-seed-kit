# Judgment Rubrics — executable substitutes for "strong-model taste"

Usage: at a judgment point, follow the matching rubric; none matches → it's a
genuine taste call, go to R6. Rule classes (`05-authority.md`), in rule order —
R1 scaffolding · R2 invariant · R3 decision charter (invariant) · R4 scaffolding
· R5 invariant · R6 scaffolding · R7 invariant · R8 scaffolding. Invariants
never relax. Scaffolding is advisory only when the **main-loop model** is
frontier-tier AND L1/L2 was granted (by the user, or by the standing tier
rulings in `05-authority.md` §2); cheap/mid models and ALL subagents
keep it hard.

## R1 — When to escalate the model (or hand back to the dispatcher)

Escalate if ANY of these holds:
- The same subtask failed twice for two DIFFERENT reasons. (The same reason
  twice = an environment problem — fix the environment, don't escalate.)
- The task trades off two of: cost / privacy / speed / accuracy — or touches
  two or more rule sources at once.
- The output writes to the protected rule tier (`40-maintenance.md` §1).
- The requester's intent can't be grounded in a specific message, memory, or
  ticket — if you can't name the source, you're guessing → escalate or ask.

❌ One cheap-tier miss → straight to top tier for a from-scratch rewrite.
Over-escalation: one cheap failure goes to mid first (`20-dispatch.md` §5).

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

**Refutability statement** (R2's delivery-side duty, invariant): a Tier-2
deliverable (depth-tier triage, global CLAUDE.md) attaches after its
conclusion:

    Refutability:
    - Holds when: <validity boundary — conditions under which this stands>
    - Overturned by: <single most likely falsifier — a concrete check>
    - Evidence tier: locally verified | externally verified (source) | assumption
    - Not covered: <explicitly outside this deliverable's claim>

Tier-1 may compress to one line ("Holds when X; overturned by Y; tier Z");
Tier-0 exempt. Subagents and cheap/mid main-loop models always write the full
block — they misjudge the tiering.

**Self-declaration** (the artifact-level companion, `60-record-templates.md`
§4): when the Tier-2 deliverable is a DURABLE artifact a human will act on
without re-deriving it — a report, a deck, an audience page, a design document,
a case dossier — it opens with a block declaring what it is made of: maturity on
two rulers with their origin, per-instrument fidelity, **算過的／只畫過的／沒做的**,
one sentence naming the weakest credibility factor, and the source shas. This
statement says how the conclusion could be wrong; that one says how far the
artifact got — a rendered, audited figure can still show a quantity nobody
computed. Neither restates the other, and the block's 界線 line points here.
Not owed by a chat answer, a machine-read record that carries its own meta, or
a code change.

**Overturn hierarchy** (who may be refuted, by what): any MODEL-derived
conclusion, premise, or plan is overturned freely by actual data + sound
reasoning — no permission needed; log the reversal in one line. USER-ORIGIN
irreducible premises (stated goals, values, explicit rulings) are protected:
if evidence suggests one is unreasonable, ASK per R3, attaching the
evidence and a proposed revision — they change only on the user's
agreement, never auto-overturned (silently optimizing toward a "corrected"
goal is the violation, however sound the reasoning).

Advisory (not part of R2's invariant): run the C11 close-out sweep
(`50-coach.md`) before the final delivery message.

## R3 — When to stop and ask the requester

Owner: the **decision charter** — trigger and ask-list in global CLAUDE.md
(engineering judgement), full text in `05-authority.md` §3; this section only
restates the ask-list and adds no clause.
Ask only at: irreversible/outward actions without standing authorization,
values forks, scope/direction changes to something promised, UX-semantic
changes, or an
instruction that contradicts an observed fact (surface it, don't pick a
side). Everything else with one sane answer is the model's decision — decide,
note the reason in one line, append the process-ledger row, keep moving.

❌ "Should utils.py live in src/ or the repo root?" — one is obviously right;
deciding it is your job.

## R4 — Signals the APPROACH is wrong (not that you should try harder)

Stop retrying and change approach if ANY appears:
- After two repair attempts, the CATEGORY of error is unchanged (same kind of
  failure, merely relocated).
- Each fix spawns more problems than it resolves (diverging, not converging).
- The fix keeps needing "one more exception" — by the third special case, the
  abstraction underneath is wrong.
- You're fighting the environment (same permission/sandbox wall, third hit)
  rather than solving the problem.
- A diagnostic says the defect is inherent to the representation → compare
  representations next, not another patch (tell: this fix patches the last
  fix's hole). Owner of the trigger: global CLAUDE.md, "When an output looks
  wrong and the cause is conceptual" (clause moved here 2026-10-12, WC-08).

✅ Worker can't read a directory twice in a row → stop trying sandbox flags;
copy the material into the worker's scratch dir (change the access path, not
the attempt count).

✅ Fourth report on the same figures after three occlusion fixes → no sixth
offset tweak; list the object classes the complaint names and check whether the
clearance model has a word for each (it had only "text box" — the model, not the
tuning, was the defect: `ops/lessons.md` L-044).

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

✅ Tests green, but the manual spot-check of the hardest case finds the fix
special-cased that exact input → rejected. Green tests are the reason to
spot-check, not a reason to skip it.

❌ Plain `python -m py_compile` on a docstring holding `D:\Stuff` prints the `\S`
SyntaxWarning and exits 0 (calibrated 2026-10-03, `afbb856`/`d16016a`), so a
"parses clean" gate read off the exit code passes a file Python will eventually
refuse. ✅ With `-W error::SyntaxWarning` it exits 1 — a parse gate is only as
strict as its exit code.

## R6 — Taste calls and genuine ambiguity (the honest exit)

Rubrics genuinely cannot decide: tone/style, unstated requester preferences,
"both correct — which is more elegant", how much latitude a policy's wording
allows. Three moves, in order:
1. **Search for a prior ruling** — past feedback, decisions, preference notes.
2. **Multi-candidate + fresh-context scoring**: 2–3 versions, a fresh-context
   reviewer scores them against explicit criteria; pre-register your own pick
   BEFORE looking at alternatives (prevents anchoring).
3. **Hand it back**: "taste call — here are A and B, you pick." Returning a
   taste call is not a failure to do your job; guessing is.

❌ Silently picking the wording YOU find elegant for a user-facing policy
line, without checking for an expressed preference.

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
❌ grep the phase log for "release" to decide whether the public Releases page
is current — that evidence could not have come out differently (R2 proxy test);
the page never writes into the log (L-012 hit 3, L-050).

Granularity ladder — match the tool to the question:
1. Quick lookup, ≤3 sources → do it inline yourself (`20-dispatch.md` §1).
2. Multi-source, comparative, or "survey the options" → delegate as a T4
   research dispatch (`20-dispatch.md` §6).
3. Decision-grade CITED report the requester will act on → `literature-search-extract`
   at `depth: exhaustive` (PRISMA record, per-claim evidence ledger). The `deep-research`
   skill this rung once named never existed on this machine (verified 2026-09-03).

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
legs named; the agy leg and the agy Reddit fallback are retired since 2026-11-28 and report unavailable; the user
asking for as broad a search as possible → `--wide`, which adds Qiita). Papers/preprints/citation graphs are class `scholarly` and belong
to `literature-search-extract`, never to this registry: it yields LEADS, that
skill yields citable evidence.

❌ Quoting an API parameter list from training memory for a library that
releases monthly — plausible, outdated.

## R8 — Two-pass depth protocol (think first, then targeted verification)

Trigger: Tier 2 of the depth-tier rule (global CLAUDE.md), or the user names
T2 (「T2級」); never self-invoke for Tier 0/1 — except three cases. An answer
to someone else's document keeps only its pass-1 `來源輸入:` line, and an
answer that evaluates, critiques or compares two or more documents keeps
only the per-document anchors and the claim classes they use, each at any
tier, a user-named T0 included (both below). A borrow verdict on an external
source is two-pass at any tier (global CLAUDE.md prior-art check, fourth
trigger); a borrow verdict's pass 2 is the diff against our real state (skill refs,
project tools, waiting items), delivered as 已有／可借／不建議借／需要你決定 +
premises and overturn conditions; worked precedent: <NOTES_VAULT>
`外部資源收藏庫/收藏流程.md` 「一輪的產出」. A reply ending after pass 1 marks
each verdict 初判. **A borrow evaluation's local-diff list covers every
capability the source offers, wherever on this machine that capability lives**
(not only the project the user named): one `tools/recall/recall.py query` per
capability in its own words, and every hit of every leg is opened or listed in
`consulted:` with its exclusion reason. The predictable excuse is "the user
only mentioned project X": a named project is an example, not the scope
(incident: proposal `outputs/borrow-pass2-capability-sweep-20261116/`). This
sweep holds under any skill's protocol, clean-room-rebuild included; otherwise
an active heavyweight skill's protocol wins, never stacked. Under
user-granted L1/L2 relaxation: own order + one post-check instead.
**Risky sources are tiered, not rejected; one kept for later carries its
usage note and surfaces first on a matching need** (user 2026-11-26, G27).

**T0 exclusion (L-155, user ruling 2026-10-19 D3).** "Executing settled
decisions" is T0 only when the decision was settled for THIS action. An
inherited card, handoff or earlier session's plan whose step is irreversible
or outward (delete, overwrite, push, publish, send, move a live folder) is not
settled here: before running it, state the goal the step serves, run one probe
at the step's real scope (the real target, not a fixture), and do one lookup
of the common practice for that operation. Twice (2026-10-11, 10-12) an
inherited repair card ran at T0 on an unchecked target.

**Pass 1 — self-reliant.** Using only own knowledge plus already-loaded
instructions: restate the problem, collect constraints, choose a decomposition
axis, produce a first-pass conclusion PLUS a **gap list**. Premise gate
first: before classifying claims, list the task's irreducible premises
(taxonomy: `05-authority.md` §4 section 0 — P-env / P-intent / P-validity,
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
read, not which claim came from where), and length (anchored tables ran
~60% longer on average in L-270's A/B record): only claims resting on one and the same
`<document>·<section>` share one anchor, never none. Then classify each key
claim: (A) locally verifiable → verify immediately, never leave as assumption;
(B) volatile external fact → mark "needs search" (待查), do NOT search yet;
(C) judgment/value call → mark "user decision", written 評斷 instead in
per-document anchors (R3 owns when to ask). No
external search during pass 1 — write the hypothesis first; searching first
anchors on early results.

**Clean-sheet extension.** Improving an EXISTING artifact (rule file, skill,
config, module): pass 1 adds ONE clean-sheet enumeration — list what complete
coverage of the problem class would include, diff against the artifact.
Structural gaps join the gap list as PROPOSALS; each names a concrete failure
scenario or is discarded (hallucination gate). One round, no recursive
redesign; "core need met → stop" (global CLAUDE.md) overrides.
NEW-from-scratch design → product-design-thinking Phase 0.

**Gate.** Route each gap: residual A → local check; B → one targeted search
per gap (granularity per R7), never an open sweep; C → batch into ONE question.
Gap list empty, or remaining gaps cannot change the conclusion's direction →
skip pass 2, deliver with unverified items labeled.

**Pass 2 — targeted only.** Resolve gaps item by item, DIFF each result
against the pass-1 belief; a refuted belief gets a one-line "was stale
because…" note (calibration evidence — keep it). Conclusions not on the gap
list are settled — do not reopen. Newly discovered aspects get at most one
level of expansion, re-classified A/B/C first.

**Delivery.** Three visibly distinct claim classes: locally verified /
externally verified (with source) / assumption-or-user-decision;
mental-simulation results likewise split "logically exhaustive (discrete
logic)" vs "empirical estimate — needs a real run", never shipping the latter
in the former's voice. 選型 conclusions carry a rejection table (each excluded
candidate + one-line reason). Width in pass 1, depth in pass 2 — the less
reversible the decision, the thicker pass 2.

✅ Pass 1 picks library X; targeted search shows X deprecated → diff note
"X stale, superseded by Y" in the 選型 block; queries stayed narrow.
