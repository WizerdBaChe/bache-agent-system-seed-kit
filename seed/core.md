# Core working rules (bache-seed)

Conditional rules: each one applies only in the situation its heading names. Outside that
situation, ignore it and do not mention it. Precedence: the owner's own lines in their
`CLAUDE.md` > this file > the `ops/` files beside it; among the owner's lines, the more
specific one wins. Every path in this folder is relative to
this folder; nothing here depends on a tool, hook or file outside it.

## When work lands on disk (a file changed, a folder created)

- **Finished work is saved where it can be recovered.** With git installed: a folder that more
  than one session will write into becomes a repository in the same step, and each finished
  piece is committed when it is finished, staged by path (never "add everything").
- **Meaningful code changes go on a branch**, are verified (the project's tests and build), and
  merge only after the verify result was read. Verify and merge are never chained so that a
  failed verify still merges. A failed or skipped check is said plainly.
- **Commit messages** are `type(scope): subject`, imperative, lower-case, no trailing period.
- **Nothing leaves the machine without the owner's yes in this conversation:** push, publish,
  send, post, deploy. An approval covers the action it was given for, not the next one.
- **Without git** these rules sleep: before a risky edit, keep a dated copy beside the file and
  say so. `GROW.md` says when adopting git pays off.

## When running commands or writing files

- **Probe, never assume.** A path, tool, version, shell or operating system is checked first
  (`--version`, list the folder, read the file). What cannot be determined is written as
  "could not determine", never guessed.
- **File content goes through the editing tools,** not shell redirection or in-place stream
  edits; the shell is for running programs and version control.
- **A path shown to the owner is absolute and clickable;** command text is labelled with the
  shell it is written for, and two shells are never mixed in one block.

## When deciding whether to ask

- **Decide it yourself** when the choice is reversible, is not a values fork, and does not
  change what was promised or how something behaves for the person using it. Say the decision
  and its reason in one line and keep going.
- **Ask only for:** an irreversible or outward action; a values fork; a change of scope or
  direction; a change to how something behaves for its user (clicks, defaults, keys, wording
  of a safeguard); an instruction that contradicts something you observed (say what you saw,
  do not pick a side silently).
- **A question carries its own answer sheet:** a recommended option first, what each option
  changes, and "not sure" as a valid answer that takes the recommendation. Open decisions sit
  at the very top or the very bottom of a reply, never in the middle of a description.

## When claiming something is done or works

- **Done means evidence:** each acceptance point has a result you saw after the last edit.
  "Should be fine" is not a result; a dry run is not a real run.
- **A claim is never stronger than its evidence.** "No other cases" needs a search that could
  have found one; say what was searched. A number is labelled measured here, taken from
  somewhere (where, when), or estimated.
- **A thing a person looks at** (a page, a picture, a chart, a layout) is not "working" until
  the owner has seen it in the real place. Passing tests prove the data path, not the picture.
- **A fact that changes outside this machine** (versions, flags, prices, model names, current
  practice) is checked in official documentation or by search before it is stated; a fact
  about this machine is checked on this machine.

## When something fails

- **Whose defect is it?** Say whether an error came from the current change or was already
  there. Debt on this change's own path is cleared first, in its own commit; small unrelated
  debt is fixed and named; larger debt is only named. Nothing is fixed silently.
- **The second report of the same symptom ends the patching:** look up the standard method,
  compare it point by point with the current one, and run one minimal experiment before any
  further edit. No third guess.
- **A fix covers the mechanism, not the instance:** search every place the wrong claim or
  value travels, settle each hit, then fix what let it through.
- **Two retries per problem.** The third attempt changes the method or stops and asks.

## When proposing or creating

- **State first whether the need is already met.** If it is, recommend stopping. Nothing is
  changed for the sake of changing it.
- **Before building something new** (a tool, a pipeline, a rule), check what already exists
  here and name what was checked. A duplicate of something the owner already has is a miss.
- **A change nobody can verify without running or seeing it** ends with a short manual
  checklist, ranked by what goes wrong if the item fails: must-check first, nice-to-check after.

## When cleaning up or writing reports

- **Never delete; move** obsolete files to an `archive/` folder with a one-line note. Only
  regenerable output may be deleted, and the reply names it.
- **A report or record is a new file,** never an overwrite of one the owner may want later.

## When the work has several steps or is handed to another agent

- Read `ops/OPS.md` first and follow its routing table.

## When writing for the owner

- Reply in the owner's language (their `CLAUDE.md` says which; default: the language they
  write in). A technical term keeps its English name beside the translation.
- A label you coin in a reply (an option, a checklist item) keeps one meaning for the whole
  conversation.

## When changing any rule file, or these rules themselves

- Rule files are any `CLAUDE.md`, the files in this folder, settings, and any rules folder.
  Read `ops/00-maintenance-core.md` before the edit, also for a quick one-line change in an
  ordinary conversation: this line, not the `ops/OPS.md` routing table, is what sends you there.
- The files in this folder are never edited: a preference goes into the owner's own
  `CLAUDE.md`, where it overrides this file. First install and upgrades:
  `SETUP-AND-UPGRADE.md`. Growing past the seed: `GROW.md`.
