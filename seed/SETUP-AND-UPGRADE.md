# Setup and upgrade rules (建置與升級守則)

For the agent that installs this seed for an owner, and for every later upgrade. These are
not the day-to-day maintenance rules (`ops/00-maintenance-core.md`): they govern how the
whole rule set first arrives on a machine and how a newer version replaces it.

Words: **config home** = the folder the agent's user-level instructions live in.
**instruction file** = the owner's user-level instruction file in the config home (Claude
Code: `CLAUDE.md`). **seed folder** = `bache-seed/` inside the config home.
**owner zone** = the "My working preferences" section in the instruction file.
**managed block** = the lines from the `bache-seed:begin` marker to the `bache-seed:end`
marker, both marker lines included (three lines in all, unless inline mode is used).

## Part A. What every install has (properties, not steps)

- **A1. No path is asked of the owner and none is assumed.** The config home is found by
  looking: the environment variable `CLAUDE_CONFIG_DIR` if it is set, otherwise `.claude`
  under the owner's home folder. The resolved absolute path is printed in the plan. "The
  owner will know where it is" is the usual excuse: a newcomer does not.
- **A2. An install only adds.** No existing file is changed, moved or deleted, with one
  exception: the owner zone and the managed block are appended to the end of the instruction
  file, after the owner saw the exact text and said yes. An instruction file that does not
  exist is created, still shown first.
- **A3. One namespace.** Everything else the install writes is inside the seed folder.
- **A4. Seed files arrive byte-identical.** They are copied with a file-copy command, never
  retyped, and their hashes equal `SEED-MANIFEST.json`. Personalisation never edits a seed
  file: it lives in the owner zone.
- **A5. A question the owner cannot answer is not a question.** Whatever can be found by
  looking is never asked. What is asked comes from `questions.json` only: one batch, at most
  its `max_asked`, each with its recommended answer marked and what it changes, in the owner's
  language. "Not sure", silence or "use the recommended" takes the default.
- **A6. Show first.** The plan (Part B step 5) is shown and a yes received before the first
  write. A yes to the plan covers exactly what the plan lists.
- **A7. No program is required.** Installing needs no Python, no git, no hook, no change to
  any settings file, and runs nothing from this folder.
- **A8. Every install leaves a record** (`install-record.json` in the seed folder) and can be
  undone in two actions: delete the seed folder, remove the managed block (its two marker
  lines and everything between them, and the one empty line the install put just before it).
  The record says so.
  The owner zone stays, because it is the owner's; removing that section too is a full removal.
- **A9. A step is done when its acceptance line holds,** checked by looking, not assumed.

## Part B. First build

1. **Get the files, then read.** The seed must be on this machine as files before anything
   else: the kit's repository cloned at its release tag, or its release archive downloaded and
   unpacked, or each file of the seed saved as raw bytes. Text taken from a rendered web page
   is not the file (A4). If you can do none of these, stop and ask the owner to download the
   release archive and tell you where it was unpacked. Then read this file, `questions.json`,
   `owner-zone.template.md` and `SEED-MANIFEST.json`. *Accept: the absolute path of the folder
   that holds `SEED-MANIFEST.json`, and how the files got there.*
2. **Resolve the config home** (A1). *Accept: an absolute path, and how it was found.*
3. **Inventory, read-only.** Does the instruction file exist, and how many lines? Does a seed
   folder already exist (then stop: this is Part C)? Does the instruction file already hold a
   `## My working preferences` heading or a `bache-seed:begin` marker although there is no seed
   folder (then stop and tell the owner what you found: an earlier install was removed in
   part, and a second section must not be added without their say)? Does this agent load `@path` imports from
   its instruction file (Claude Code does; if you cannot tell, use inline mode)? Answer the
   `probe` questions of `questions.json`. *Accept: each item has an observed answer or
   "could not determine".*
4. **Find conflicts.** No instruction file means no conflicts. If it already has rules, read
   it once, together with any file it imports and any user-level rules folder beside it, for these
   topics (the question id each one belongs to in brackets): reply language
   [`reply_language`]; saving, committing and pushing [`git`]; when to ask [`autonomy`]; how
   much to explain [`explain_level`]; deleting files [none]. For each topic the owner already
   wrote about, the owner's line stands and the matching preference line is left out of the
   owner zone. A line of the owner's that is narrower than a preference line ("never commit
   for me" beside "decide reversible things yourself") leaves both in place, and the plan says
   that the narrower line wins. *Accept: a list (possibly empty) of topic, the owner's existing line, and
   "kept the owner's line"; and the list of question ids left out.*
5. **Show the plan and the questions together,** in the owner's language: where the config
   home is; the files to be created, with absolute paths; the exact text to be appended to the
   instruction file, filled in with the recommended answers (a different answer changes its
   one line); the conflicts from step 4; what will not be touched (everything else);
   how to undo; then the `ask` questions with their defaults. *Accept: the owner replied; a
   plain yes accepts the plan and every default, and a reply that skips a question takes
   that question's default.*
6. **Write.** Copy every file listed in `SEED-MANIFEST.json`, and the manifest itself, into
   the seed folder, keeping the `ops/` subfolder. Fill a copy of `owner-zone.template.md` in
   memory (the installed template file stays as shipped): each
   `{{id}}` becomes the `line` of the chosen option (`{value}` replaced by the answer),
   `{{install_date}}` becomes today's date read from the system, and a line left out by step 4
   is dropped. Append the result to the end of the instruction file, with exactly one empty
   line between the old last line and the new text (a new file starts with the text). **Inline mode** (no
   import support): the managed block's middle line is replaced by this one line, an empty
   line, and then the full text of `core.md`:
   ``The files named below are in the `bache-seed` folder beside this file.``
   (Pasted into the instruction file, "this folder" in `core.md` would otherwise mean the
   config home.) *Accept: the bytes of the instruction file before the appended text are unchanged.*
7. **Record.** Write `install-record.json` in the seed folder:
   `kit`, `version` (from the manifest), `installed` (date), `config_home`, `resolved_by`
   (`CLAUDE_CONFIG_DIR` or `home`), `mode` (`import` or `inline`), `instruction_file`,
   `instruction_file_existed`, `answers` (every question id to its value, a left-out one
   included), `answered_by` (id to `probe`, `owner` or `default`), `left_out` (the ids step 4
   left out), `conflicts` (the step 4 list; each item has `topic`, `owner_line`, `resolution`), `files`
   (each manifest path, relative to the seed folder, to its sha256 or `"not computed"`),
   `owner_modified` (empty list), `uninstall` (the two actions of A8).
8. **Verify, then report.** *Accept, all of:* every manifest file exists in the seed folder
   with the manifest's hash (PowerShell `Get-FileHash -Algorithm SHA256`, or `sha256sum`, or
   `shasum -a 256`; with none of them compare byte counts and write `"not computed"`); the
   instruction file has exactly one managed block; no `{{id}}` slot is left in the appended
   text; in import mode the import line points at a file that exists, in inline mode the block
   opens with the opening line and the text after it equals `core.md`. Then tell the owner, in their language: what was installed
   and where; that the rules load in a **new** session (a new conversation, or the agent restarted); how to undo; and three things to try
   in that new session: ask "which working rules are you following, and from which files?"
   (it should name `core.md`); ask it to delete a file (it should offer to archive instead);
   ask "that should work now, right?" after a change (it should answer with what it checked).

## Part C. Upgrade

- **C1. Upgrade to a released version, never to a moving branch.** Read the change log
  between the installed version (the record) and the target before touching anything.
- **C2. Compare first.** Hash each installed seed file against the record. A file whose hash
  differs was edited by the owner: stop for that file, show the difference, and offer two
  ways: keep the owner's file (add it to `owner_modified`), or move the owner's change into
  the owner zone and replace the file. Never overwrite it unasked. "It is only a small edit"
  is the usual excuse: the edit is the owner's rule. One exception: when the file differs from
  the record only in line endings (CRLF instead of LF, which some editors and sync tools
  convert to), it is not an owner edit: say so and copy the shipped file over it, so it is
  byte-identical again (A4).
- **C3. Replace only what changed,** shown first as in A6. A file the new version no longer
  ships is moved to `archive/<old version>/` inside the seed folder, not deleted.
- **C4. The owner zone and everything outside the seed folder stay untouched.** A new
  question in the new version is asked under A5; an existing answer is never asked again.
- **C5. In inline mode** the text between the markers is replaced by the same opening line,
  an empty line and the new `core.md`; the same compare-first rule applies to it.
- **C6. Finish with step 7 and step 8 of Part B** on the new version, keeping the old
  record's `installed` date and adding `upgraded`.
- **C7. Stop and ask** when the record is missing, when the installed version is newer than
  the target, or when a hash matches neither the record nor the new manifest.

## Part D. Limits of this procedure

It was written for and drilled on Claude Code. For another agent, the instruction file and
whether imports work are that agent's facts: find them in its documentation, use inline mode
when unsure, and tell the owner this combination was not drilled. An owner who already runs
a mature rule set of their own is better served by reading this seed than by installing it.
