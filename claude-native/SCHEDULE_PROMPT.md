# Ralph loop driver — background variant via /schedule

This prompt is for the `/schedule` skill, which fires a fresh **remote**
Claude agent on a cron schedule. Unlike `/loop`, every invocation is a
brand-new agent with zero prior context — true Ralph semantics, no
subagent trick required.

Use this for **background coding**: "every 30 minutes, advance the
project by one ticket; PRs accumulate while you sleep."

## Each scheduled fire

1. Read `STATUS`. If it contains `DONE` or `STOP`, exit immediately. (If
   you control the schedule, you can also delete the routine via
   `/schedule` from your interactive session.)

2. Read `SPEC.md`, `TODO.md`, `NOTES.md`.

3. Find the first unchecked task (`[ ]`) in `TODO.md`. If none, write
   `DONE` to `STATUS` and exit.

4. Implement that task. Write code, run tests, verify it works.

5. If you discovered something a future iteration should know, append a
   dated entry to `NOTES.md`. Format: `## YYYY-MM-DD — title`.

6. Mark the task done in `TODO.md` (`[ ]` → `[x]`).

7. (If the project is a git repo) Commit with a message like
   `ralph: <task summary>`. Optionally push and open a PR.

## Hard rules

- One task per fire. The cron interval is the iteration boundary — don't
  chain.
- Never edit `SPEC.md`.
- If blocked, append the blocker to `NOTES.md` and exit cleanly. The
  next fire (or a human) will pick it up.

## Cadence suggestions

| Use case | Schedule |
|---|---|
| Active development, you're at the desk | every 5–15 minutes |
| Background grinding, walk-away | every 1–4 hours |
| Overnight backlog | once at start of off-hours, longer iter timeout |
