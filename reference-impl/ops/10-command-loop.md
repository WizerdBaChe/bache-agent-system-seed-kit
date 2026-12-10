# The Command Loop — SOP for handling any non-trivial instruction

Each step: what to do → why → one constructed positive example (✅) and one
negative example (❌). Examples are illustrative, not incident reports.
Numeric thresholds are defaults — adjust per project, but never silently.

**How the steps bind** (`05-authority.md` §1): a step marked `[invariant]`
binds every model. Steps 0, 2, 4 and 7 are a dispatcher's usual order of work
and bind nobody who orders it differently and reaches the same end. Steps 8
(close-out) and 8a (publish) are the chains the user's words start: they bind.

## Step 0 — Restate the order
Before touching anything, fill four boxes (out loud if the task is complex):

1. **One-sentence end state** — what the requester wants to exist afterward,
   not the action they named.
2. **Type**: look up / build / change / research / review / decide.
3. **Scale**: trivial (do it yourself) / one worker / many workers / multi-day.
4. **Your role**: dispatcher (break down, delegate, receive) or worker (you got
   a pre-broken ticket — execute steps 4–8 only, skip dispatch-facing parts).

**Why**: every later branch hangs on this; requesters name an action when they
want an outcome.

✅ "audit all config files" → end state: "one table, per file: issues found +
keep/fix/retire verdict." ❌ Taking it literally and producing 40 prose reviews
nobody can act on.

## Step 1 — Check the ledger before acting [invariant]

Three quick checks: (a) task tracker — already started, maybe half-done?
(b) past notes of this project (phase log, journal, digest) — already hit and solved?
(c) skill/tool catalogue — a tool for exactly this already exists?

**Why**: the dominant waste in long-running agent environments is reinvention.

✅ Grep the tracker, find yesterday's half-finished migration ticket, resume it.
❌ Rebuild a report generator that already exists; two mechanisms now disagree.

## Step 2 — Route it: three gates, in this order
1. **Decision gate**: irreversible action, value fork, or conflict with a prior
   commitment? → ask the requester first (`30-judgment.md` R3).
2. **Delegation gate**: over the size threshold (`20-dispatch.md` §1)? →
   delegate; otherwise do it yourself.
3. **Model gate**: pick the tier explicitly (`20-dispatch.md` §4) — never let a
   dispatch silently inherit the parent's model.

**Why the order matters**: dispatch first and discover you needed to ask → the
output is wasted; do it yourself first and discover it should have been
delegated → your context is polluted with raw material.

✅ Ask the one question only the requester can answer first, then run a dozen
technical decisions autonomously. ❌ Run three subagents for an hour, then ask
"is deleting the old data acceptable?"

## Step 3 — Ledger before action [invariant]

Anything above trivial gets a ticket (status/owner/blocked-by — a 3-line stub is
enough; location and format: `60-bootstrap.md` §C) before work starts. Before telling the requester "I'll do X next", write
X into the ticket first.

**Worker lane**: a worker does not open or edit the dispatcher's tickets. It
leaves a short delivery index in its own output directory (what was done / what
was verified / what it could not do and why) and hands back the path; the
dispatcher backfills the ticket.

**Why**: conversations die; the ledger survives. Un-ticketed work effectively
doesn't exist after an interruption.

✅ Session dies mid-batch; the next one resumes from the ticket's partial results.
❌ "I'll remember where I was" — the half-done state lives in a lost conversation.

## Step 4 — Decompose; acceptance criteria BEFORE method
1. Break the end state into independently verifiable chunks; mark parallelism.
2. For each chunk, write machine-checkable acceptance FIRST (a command + its
   expected output). Can't write one → the chunk is too vague, re-split.
3. Map dependencies; anything independent dispatches in parallel immediately.

**Why**: writing acceptance first forces the ambiguity out; serializing
independent work is pure waste. Where a boundary contract exists
(`05-authority.md` §4) it carries this step's substance.

✅ "Chunk done when `grep -c BROKEN report.md` returns 0 and the file lists ≥1
verdict per input file." ❌ "Done when the audit looks thorough" — unverifiable.

## Step 5 — Dispatch with the full contract [invariant]

Pick a template from `20-dispatch.md` §6. Pre-send checklist: goal & motivation
✓ / machine-checkable acceptance ✓ / report format ✓ / redlines ✓ /
self-sufficient materials ✓. A spec longer than ~20 lines (default) goes into a
file the worker reads, not into the prompt.

**Why "self-sufficient materials"**: a worker that cannot read a path it needs
tends to fabricate instead of reporting the gap.

✅ Copy the interface spec into the worker's scratch dir, list it under "read
first". ❌ "Follow the conventions in our internal docs" — the sandbox can't see them.

**A system-state repair batch of any kind is ordered by level** (e.g. HMI
warnings, drift, registry or config repair, cleanup rounds): the main loop fixes
the core items first; the small leftovers then go to one cheaper-tier gated
dispatch (tier: `20-dispatch.md` §4; criterion 0e7186ba-6-1). Excuse: "all small, one pass" — the core fix
changes what the leftovers are (user 2026-12-01, feedback sheet E3:
「核心問題先處理再派便宜模型收小問題」, 「修復各類系統狀態」).

## Step 6 — Three-gate intake (applies to your OWN output too) [invariant]

Gates in order; acceptance criteria are read as originally written — never
relaxed at execution time.

1. **Spot-check** (anti-gaming): personally pull 1–2 critical sections,
   starting with the worker's named weakest point (`20-dispatch.md` §7; one
   with no location is a fake limitation). Look for
   hardcoded fixtures and fake limitations. **Real limitation** = verifiable
   evidence of why + what a fix would take. **Fake limitation** = one
   unsupported sentence, no root cause, no path forward → strip and re-verify.
2. **Red-team** (conditional): runs unattended, writes user/production data,
   is a rules/policy document, or is a generated draft or analysis a reader will
   rely on (notes, derivations, handoff findings) → fresh-context reviewer
   (`code-reviewer` or a read-only sonnet worker), never the author; the record
   names the reviewer. A change
   set of the review-before-main class is reviewed on its branch BEFORE the merge
   and carries the `Reviewed-by:` trailer (`rules/review-before-main.md`); a
   behaviour-changing fix made after that review gets a delta review before the
   merge (end condition: that rule's last-full-review bullets), and the closing trailer
   names `Reviewed-through: <last reviewed sha>` on a commit that changes no class
   file (the commit carrying it is not covered by it). The brief carries the whole diff +
   the spec section it implements, never only a focus-file list.
3. **Sign-off**: every step-4 criterion checked against actual evidence. For
   mechanism deliverables (cron, hook, service): demand **living proof** — an
   artifact from one successful real run, not code that looks right.

✅ All tests green → still pull one tricky case → find the "fix" special-cased
that exact test input → reject despite the green suite.
❌ "The worker says all checks passed, and it even pasted the output" → pasted
output is claims, not evidence, until spot-checked.

## Step 7 — Zoom out after every deliverable
Ask three questions: (a) does this make another part of the plan redundant or
wrong? (b) did it surface something more urgent than the planned next item?
(c) is the ticket backfilled, and what is the next ticket?

**Why**: with parallel workers, only the dispatcher holds the whole-plan view —
each worker can be individually correct while the aggregate drifts.

✅ A smoke-test chunk reveals live breakage → reorder the queue, update the
ticket, explain the reorder when reporting.
❌ Keep executing the original plan even though chunk 2's result made chunks
5–7 pointless.

## Step 8 — Close out [invariant]

1. **Report**: one-sentence conclusion first → key details → next step. Large
   deliverables by path, not pasted. A defect fix's report answers one question:
   **did this fix add or extend a second implementation of a behaviour?** Yes
   → name the shared cases and the parity check that bind it to the first, or
   call it a defect left open (design guide AP-74). "It mirrors the original
   faithfully" is not an answer: a hand copy drifts on the next edit to either side.
2. **Feed the loop**: route the lesson per `40-maintenance.md` §2
   (`intake.py add` refuses a draft that restates an existing card and names the card to append to). A global-level pitfall is ONE
   command: write a draft (format: `tools/closeout-intake/README.md`) then
   `python tools/closeout-intake/intake.py add --from <draft>` (a draft whose
   carrier is already in force is born folded and the output prints `born folded`); a recurrence is
   `intake.py event L-nnn --kind recurrence --held yes|no --note "…"`. Never
   edit `ops/lessons/` or `ops/lessons.md` by hand (the guard denies it). A
   decision with rejected options, a ≥2-round problem, or a plan deviation also
   lands in the project's decision journal (`60-bootstrap.md` §G). A subsystem
   defect (skill / tool / hook / rule) met mid-task and not yet recorded is ONE
   `ledger.py feedback` row (`tools/feedback-pool/README.md`); `feedback.py
   report --mine` lists this session's rows — a `left` one is named in the
   report, never absorbed.
   **Ad-hoc methods are part of the record** (user ruling 2026-11-02, sheet
   C2, every close-out): a search, inventory or sweep the session improvised
   (a one-off script, a grep chain, a hand census) is listed in the digest
   entry (item 4) as an `ad-hoc:` line, with one verdict each — keep as is /
   speed up or extend (name how) / promote to a shared candidate (`asset-vault`
   candidates shelf, or a proposal for a tool). None used → `ad-hoc: none`. A
   session that writes no digest (item 4's skip cases) puts the same line in its
   final report. "It was a one-off" is the verdict to write down, not a reason
   to skip the line.
   **Problems met are part of the record too** (user ruling 2026-11-09,
   quote-ref <ref>, every close-out): each problem the session ran into
   and the way it was solved is one `hit:` line in the digest entry (problem →
   what solved it). A hit a future session would run into again is captured
   where that session looks first, so it does not pay the detour in tokens
   again: the shorter route or method → a lesson (`intake.py add`) or the owning
   tool's README; a helper that would serve other sessions → a shared tool
   (the `ad-hoc:` promote verdict above). Nothing hit → `hit: none`. "It is
   solved now" is the usual excuse: solved here, it is still unknown to the
   next session. A session that writes no digest entry puts the `hit:` line in
   its final report instead.
3. **Reconcile commitments**: everything you said you'd do — done, or
   rescheduled with notice? Before ending the turn, check for any ticket still
   marked active and owned by you (including one interrupted by an incoming
   message — answer the interruption, then continue the in-flight task).
   **A user ruling given after this session last edited one of its handoffs
   is answered before close-out:** `python -X utf8
   tools/handoff-lint/ruled_after.py` lists, per non-terminal handoff the
   session edited, the ledgered user rulings said after its last edit; answer
   each WARN row as folded into the handoff or as not bearing on it (the tool
   cannot tell which, and a ruling not in the ledger is never listed; scope
   and evidence: its docstring). "The builder will
   hear it" is the usual excuse: the builder reads only the handoff.
   **A handoff this session read and then committed against is answered too:**
   `python -X utf8 tools/handoff-lint/ruled_after.py --touched`; answer each
   WARN by moving the handoff to `done` (`pending.py apply <file> --verb done`)
   with a `status_note` naming the commits, or one line why not (a commit in
   its repo is a hint, not proof).
   A branch landed by `tools/land/land.py` with `--done` needs no hand trailer:
   it was bound at `start --for`, and land writes the trailers and settles it.
   A proposal this session built is closed by its commit, not by memory: the
   build commit carries `Proposal: <absolute path>` (+ `Proposal-done: yes`,
   `60-record-templates.md` §6), then, after the merge, `python -X utf8
   tools/pending-items/pending.py settle --apply` writes `spent` and each
   written file is committed in its `file_repo`; then `pending.py index`
   regenerates `~/.claude/outputs/README.md` (every proposal by status, a
   derived page) and a changed one is committed. Its `needs_ruling`,
   `orphan_trailers` and `errors` lists are named in the report, and so are
   `suggested` (a ruled proposal whose `from:` chain says the work ended, with
   no trailer: a `spent` row on the round's confirm list, below, when the
   evidence carries it, else named in the report) and `chain_open` (part
   of the chain still open). The WARN-only lists (`handoff_left_open`,
   `stale_open`, `undetermined`) write nothing and are read too; a non-zero
   `undetermined` is never clean: `ops/references/settle-report-lists.md`.
   A missed or wrong trailer
   is fixed on a follow-up commit, never by rewriting history. A Home the
   `/pending` pane wrote is never committed by the pane (user ruling Q-1,
   2026-10-25): every row `pending.py --json` marks `uncommitted` with a
   `by: user-pane|user-cli` provenance is committed by path in its `file_repo`
   (`git -C <repo> add <path>`), the message naming "user via /pending" and the
   verb; the HMI point `pending-items.status-uncommitted` is the backstop.
   **A user verb the round leaves due is one confirm list, never a report line
   alone** (user ask 2026-11-28, quote-ref <ref> of session <id>).
   Due, each row with its evidence: (a) a ruled proposal the round saw
   finished whose build carries no `Proposal-done` trailer (a side session's or
   an earlier round's build; the `suggested` list, drafted by `pending.py
   confirm-list draft`); (b) a recommended defer or withdraw of a `proposed`
   one. Write them with `pending.py confirm-list new --topic <T> --rows-file <F>
   --out <round folder>`; the draft, the list and the listing below all run
   from the default checkout after the merge (a worktree's `pending.py` scans
   the worktree's `outputs/`, blind to lists already waiting, and its path in
   the printed command dies with the worktree). A row the
   user ruled to keep as it is stays off. The report names every unconfirmed
   list with its command (the `待你確認的清單` section of the plain `pending.py`
   listing: this round's and older ones), or says `confirm list: none` when
   that section is empty. The model never runs one: the guard denies the
   ordinary run, not a deliberate wrapper (`tools/pending-items/README.md`
   STRENGTH). "The user can press it on the pane later" is the usual excuse:
   an item named only in a report waits for the next big cleanup, the pile-up
   this answers.
4. **Digest the session** (E-9): made a commit or delivery file, took a user
   ruling, or dispatched a subagent → append `## <date> s:<session-id-8>` plus
   did / rulings / deposits / ad-hoc / hit / next (≤10 lines) to
   `references/<project>-session-digest.md`. Pure Q&A, chat and read-only
   sessions: skip. Anti-drift fields and trigger rationale:
   `references/session-digest-e9-design.md`. A project whose registry status
   has `expects_next: false` (in-service, paused, frozen, done, archived) takes
   `next: none`, or its status goes back to `active` in the same action. Then
   `python -X utf8 tools/state-classes/statelint.py facts`: settle any ckpt-drift
   or state-contradiction it names for this session's projects (the save-time
   re-copy is `hooks/digest_facts_sync.py`; this is its backstop). **The ~/.claude
   repo is committed too, wherever the session works:** every path this session
   wrote under `~/.claude` (the digest, the `references/PROJECTS.md` cells the
   hook re-copied, a memory record, a proposal) is committed there before the turn
   ends, even when the session's own repo is another one, by the commit ritual of
   `ops/references/shared-tree-git.md` §2 (branch check, own paths only,
   `git -C "<CLAUDE_HOME>" commit -F <msgfile> -- <paths>`); a
   canonical checkout found off `main` is §1's stop, not a commit, and a path
   that also holds another session's uncommitted hunk goes through
   `tools/own-hunk-commit/own_hunk_commit.py --repo "<CLAUDE_HOME>"` (§2 item 2: a pathspec commit takes
   the whole file); a hunk mixing both edits is left and named in the
   report. "My repo is
   closed" is no excuse: closing only the working repo leaves these for no one
   (user ruling 2026-11-01, M2 of
   `outputs/cross-repo-closeout-leftovers-20261101/`). A session closing out in
   `~/.claude` while the HMI summary still lists a leftover (`writer closed out`)
   disposes of it by `ops/references/shared-tree-git.md` §4a or triages it to the
   user (M3, same date). The backstop at the turn's end is
   `hooks/home_uncommitted_notice.py` (Stop, never blocks): it lists the paths
   this session wrote under `~/.claude` that are still uncommitted, and says
   whether the canonical checkout is on `main` (commit now) or off it (commit
   once it is back; still off when the session ends → §4a). **Every repository
   this session ran a git command in has its canonical checkout on its default
   branch when the session ends** (`git -C <repo> branch --show-current`;
   checked whether or not a digest is written): one this
   session moved is put back (merged, or the work moved to a worktree); one
   found off it and not this session's is named in the reply and the digest's
   `open:` (`ops/references/shared-tree-git.md` §1, user ruling 2026-11-18).
   **The same repositories hold no untracked, unignored entry this session
   produced** (`git -C <repo> status --porcelain --untracked-files=normal`,
   `??` rows): each is committed by path or covered by a `# class:`-keyed
   `.gitignore` block; one that is not this session's is named as such in the
   reply. "Only Write/Edit paths count" is the excuse: runner- and script-written
   records are the files this misses (motion-video-lab r31/r38, oneshot-lab r2b,
   2026-11-30). The backstop is `hooks/project_untracked_notice.py` (Stop, never
   blocks; ~/.claude excluded, the hook above owns it; it also reads the repo the
   session started in and cannot attribute entries, so a listed one may be a
   peer's, and a `cd` in one call with `git` in a later one is not seen). User ruling 2026-11-30,
   option A of `outputs/closeout-untracked-outputs-20261130/`.
5. **Close-out chain on 「收掉」/「收工」** (user ruling 2026-09-21; global
   CLAUDE.md keeps the trigger and the push authorization, this is the body —
   moved here 2026-10-12): 收掉 = drive the WHOLE chain to done without
   re-asking — push → PR → merge → tag/release (if the project releases; project slots
   `vcs-remote`, `release`, `ci` in `ops/references/project-slots.json`) →
   verify branch deletion + CI/deploy → re-read what landed on the shared
   default branch after this session's merge (`ops/references/shared-tree-git.md`
   §2a, second read) → when this session's commits in `~/.claude` touched
   `hooks/`, `settings.json`, `tools/hook-proof-of-life/` or
   `tools/system-hmi/`, `python -X utf8
   "<CLAUDE_HOME>/tools/system-hmi/hmi.py" collect --due` (4-7 min;
   give the call a 600 s timeout or run it in the background): the first three
   are inputs of every hook-suite reading, the last of the HMI's own slow
   points, so such a change leaves them due, and unread they greet the next
   session as `N await a slow re-run`. Its exit code and any reading it turned
   fail are named in the report; a non-zero exit (1 a fail reading, 4 a held
   lock, 5 an invalid registry) or a timeout is reported, never retried in a
   loop, and never stops the chain: this step reads state, it is not the
   tests/build gate below. "The daily collect will catch it" is the excuse: it
   does, a day later, after every session in between has read the stale summary
   (user ruling 2026-11-10, quote 「提案同意 加入收工鏈」, option A of
   `outputs/hmi-reading-anomalies-20261110/提案單_HMI待重跑讀值收斂_20261110.md`)
   → `tools/compact-loss-audit/audit_due.py` (do what it prints)
   → the confirm lists (item 3: every unconfirmed list with its command, or
   `confirm list: none`, in the report) → checkpoint/digest (item 4) + feedback
   rows → remove this session's whole scratch folder (`<TEMP>\claude\<slug>\
   <session-id>\`, scratchpad and task outputs alike) with `python -X utf8
   tools/scratch-sweep/sweep.py self --scratchpad <the absolute scratchpad
   path the system prompt names>`. The tool checks the folder's shape, not
   its owner, so only this session's own path is passed. Anything delivered
   only there is moved to its real home or named in the report first. After
   this step the scratchpad no longer exists; a session resumed later gets
   a new one. A refusal (exit 2) or partial removal (exit 3) is named in the
   report and the chain goes on. (Other sessions' folders are never part of
   this step: they are listed on request only, `sweep.py old --days 7
   --exclude <this scratchpad> --manifest <file>`, and deleted only on the
   user's yes, from that manifest, `old --apply --manifest <file>` with the
   same `--days`.) Right after `self`: report in one line, naming the removed
   folder, then `tools/proc-picker/reap_self.py` LAST (frees RAM; never archive). Only the words 「收掉」/「收工」 authorize the
   push in this chain. After a PR merge WITHOUT those words, run the chain from
   "verify branch deletion + CI/deploy" on; a tag/release push still asks.
   Failing tests/build or a hook deny still stops the chain, said plainly. A
   half-done chain handed back is a miss.

## Step 8a — Publish chain on 「發布網站」 (user ruling 2026-10-14; point 2 revised by user ruling 2026-10-31, quote 「直接進規則就好」)

1. **The recipe is a property of the site's folder:** its project CLAUDE.md
   carries a `## Publish chain` section that names, in order: build command,
   pre-deploy gate (with its pass line), deploy command and target URL,
   live verification (what must answer what, incl. access control), and where
   the deployed version is recorded. The chain runs that section, nothing else.
   A site that declares AssetVault templates (`asset-choices.json` in its
   folder) never ships a copy that is out of sync with its asset: its gate
   step includes `python -X utf8 <WORKSPACE>/AssetVault/tools/consumers.py check
   <folder>`, and a non-zero exit stops the chain before deploy (D-40 INV-6).
2. **A missing section is written from the folder's recorded recipe; the user
   is asked only for what no record states** (project slot `publish-chain`,
   `ops/references/project-slots.json`; hooks/ops_health_nudge.py check 27 names
   a folder with a recipe and no section). Sources, read before anything
   runs: a deploy script (`scripts/deploy*`, a `deploy` entry in
   `package.json`, a `wrangler` config with its README) and a spec or README
   deploy section are recipe sources; a memory entry or the last deploy record
   is a lead, never a source on its own. A folder whose site is published by
   another repo takes that repo's section as its source, held to the same
   five-item check. The section is written as a pointer naming all five items
   (the target URL among them), committed, and named to the user in one line
   before it runs. Deploys stay at zero while any of these holds, and only the
   affected items are asked (one AskUserQuestion, each source named): an item
   no source states, or only a lead states; sources that disagree; a stated
   target URL that does not answer as the site currently does (checked
   without credentials, per point 3); a recipe with more than one deploy
   target or doing anything point 4 excludes. The answers are written into
   the section and committed before it runs. No source at all → the full
   five-item intake, answered and committed the same way. Points 1,
   3 and 4 override the recipe where they differ (a pointer section still
   carries the `consumers.py check` gate when `asset-choices.json` exists).
   Two excuses are answered here: "no section, so ask everything" asks for a
   recipe that already exists and reads to the user as a loop; "a deploy
   script exists, so run it" is the guess, since a script is not a recipe
   until its gate, live check and record are known too.
3. **Order is fixed:** build → gate → deploy → live check → record the version
   (commit + push the record repo) → one-line report with the version id. A
   gate or live check that fails stops the chain before the next step, said
   plainly; a live check never uses a credential (an access-control check
   proves the lock, not the content behind it).
4. **Authorization scope:** 「發布網站」 covers this deploy and the push of the
   record it writes; it does not authorize pushing unrelated branches,
   rotating secrets or changing DNS/zone settings — those still ask.

✅ "Done: X. Evidence: Y. Next: Z. Also: lesson L-007 logged."
❌ Answer an interrupting question, end the turn, and leave the half-finished
migration silently parked forever.

## Quick-reference card

```
0 Restate: end state / type / scale / role
1 Ledger check: ticket? lesson? existing tool?
2 Route: ask first? → delegate? → which model? (order matters)
3 Ticket before action (workers: delivery index, not ticket edits)
4 Acceptance before method; parallelize the independent
5 Dispatch: contract + redlines + self-sufficient materials
6 Intake: spot-check → red-team → sign-off (never relax criteria)
7 Zoom out: plan still valid? queue-jump? backfill?
8 Close out: report / feed the loop / reconcile commitments / digest
```
