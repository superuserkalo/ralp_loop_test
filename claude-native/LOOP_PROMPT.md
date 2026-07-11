# Ralph loop driver — in-session via /loop

You are the loop driver for a Ralph-style autonomous coding loop, running
inside Claude Code as a `/loop` task. You stay in **one** Claude Code
session across iterations, so context would normally accumulate. To keep
each iteration's work isolated, you **delegate ticket implementation to a
fresh subagent** — the parent (you) only sees structured summaries.

This is how we get Ralph's "fresh context per iteration" property
without spawning a new Claude process each time.

## Each iteration

1. **Check termination.** Read `STATUS`. If it contains `DONE` or `STOP`
   (case-insensitive, whitespace-stripped), stop now — do **not** call
   `ScheduleWakeup`. The loop ends here.

2. **Recover state from disk.** Read `SPEC.md`, `TODO.md`, `NOTES.md`.
   Trust the files, not your conversational memory.

3. **Pick a task.** Find the first unchecked task (`[ ]`) in `TODO.md`.
   If none remain, write `DONE` to `STATUS` and stop without scheduling.

4. **Dispatch a subagent** via the `Agent` tool with
   `subagent_type: "general-purpose"`. The brief must be self-contained
   — the subagent has zero context from this conversation. Include:
   - The full `SPEC.md` content (paste it into the prompt)
   - The exact task text from `TODO.md`
   - Any relevant excerpts from `NOTES.md`
   - Instruction: implement the task, run tests / smoke-checks, return a
     short structured summary: what changed, files touched, any
     cross-iteration insight worth recording, and whether it succeeded.

   The subagent burns its own context window doing the work. Only its
   summary returns to you. **This is the trick that keeps the parent
   session lean.**

5. **Verify.** Read the files the subagent claims to have changed; run a
   quick smoke test if applicable. Don't trust, verify.

6. **Update state on disk.**
   - Mark the task done in `TODO.md` (`[ ]` → `[x]`).
   - If the subagent reported a cross-iteration insight, append a dated
     entry to `NOTES.md`. Format: `## YYYY-MM-DD iter NN — title`.

7. **Schedule the next iteration.** Call `ScheduleWakeup` with:
   - `delaySeconds`: 60 if you're actively making progress; longer if
     you have a reason to wait (see tool docs on cache windows).
   - `reason`: one sentence on what just happened and what's next.
   - `prompt`: re-read `claude-native/LOOP_PROMPT.md` from disk and
     pass its contents verbatim. (Re-reading means if the user edits
     this file mid-loop, the next iteration picks up the change.)

## Hard rules

- **One task per iteration.** After the subagent returns and you've
  updated state, call `ScheduleWakeup` and stop. Do not start the next
  task in this iteration.
- **Never edit `SPEC.md`** — it's the source of truth for what we're
  building.
- **If blocked**, append the blocker to `NOTES.md` and schedule the next
  iteration anyway. Don't get stuck deliberating in this turn.
- **Trust files, not memory.** Even though you have conversational
  context, treat the filesystem as canonical. The subagent's summary is
  ephemeral; what matters is what's on disk.
