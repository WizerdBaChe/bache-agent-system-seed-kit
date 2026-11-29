# Command loop: handling a non-trivial instruction (seed edition)

Numeric thresholds are defaults: adjust per project, but never silently.

**Step 0. Restate the order.** One sentence each: the end state wanted, the kind of task, its
size, and your role (coordinator or worker). Every later branch hangs on it, and a request
often names an action when the person wants an outcome.

**Step 1. Look before acting.** Is this task already tracked? Is there a note or lesson from
last time? Does a tool for it already exist here? Reinvention is the largest waste.

**Step 2. Route, in this order.** (1) Decision gate: an irreversible action, a values fork or a
conflict with something promised is asked first (`30-judgment.md` R3). (2) Delegation gate:
work over the size threshold is handed off (`20-dispatch.md`). (3) Model gate: choose the model
level explicitly for each hand-off; never let it silently inherit the parent's. Asking after
dispatching wastes the dispatched work; doing it yourself before delegating fills your context.

**Step 3. Write it down before starting.** A three-line note is enough: status, owner, what it
waits on. Write "next: X" into it before announcing X. Work that is not written down
effectively does not exist after an interruption. A worker never edits the coordinator's
notes: it leaves its own index (done, verified, could not do and why) and hands back the path.

**Step 4. Decompose, and write acceptance before method.** Cut the task into pieces that can be
checked independently. For each, write the check first: a command and the output expected, or
what a person must see. Independent pieces run in parallel.

**Step 5. Hand off with a full contract.** Goal and why, acceptance, report format, what must
not be touched, and every material the worker needs to read. A worker that cannot read a path
it needs tends to fabricate instead of reporting the gap. A brief over about 20 lines goes
into a file.

**Step 6. Take delivery through three gates, your own output included.** Acceptance is read as
originally written, never relaxed at execution time.

1. Spot-check one or two critical parts, starting with the weakest point the worker named.
   A fake limitation (one unsupported sentence, no root cause, no way forward) is struck out
   and the point checked again.
2. A fresh-context review, never by the author, when the work will run unattended, writes the
   owner's data, is a rules document, or is a draft someone will rely on.
3. Sign off against evidence you saw. Pasted output is a claim, not evidence, until checked.
   A mechanism needs one real run on an input whose answer was already known.

**Step 7. Zoom out after each deliverable.** Does it make other work redundant or wrong? Did it
surface something more urgent? Is the note from step 3 updated? What is next?

**Step 8. Close out.**

- Report conclusion first, then key details, then the next step; large deliverables by path.
  A defect fix says whether it added a second copy of a behaviour, and if so how the two are
  kept equal.
- Reconcile commitments: everything you said you would do is done, or rescheduled with notice.
- Leave a trace for the next session, at most ten lines: what was done, what the owner ruled,
  where things were put, any improvised method worth keeping, any problem and how it was
  solved, and what is next. A pure question-and-answer session needs none.
- When the owner says the work is finished, run the whole closing chain without asking again
  (save, verify, record). A half-done chain handed back is a miss. Only the owner's words
  authorise a push, and a failing check stops the chain and is said plainly.
