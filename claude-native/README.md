# Ralph Loop — Claude-Native

Same Ralph pattern as `simple/`, but driven by Claude Code's built-in
primitives (`/loop`, `/schedule`, `ScheduleWakeup`, subagents) instead
of an external bash script.

Two variants here:

- **In-session** via `/loop` — heartbeat lives inside your Claude Code
  conversation; ticket work is delegated to fresh subagents.
- **Background** via `/schedule` — cron-fired remote agents, one ticket
  per fire, fully autonomous.

## When to pick this over the bash versions

The bash loops are portable, battle-tested, and run outside the chat —
fire-and-forget in another terminal. This claude-native version trades
portability for **chat-side ergonomics**:

- Live in the chat — watch progress, peek at tool calls, intervene
  anytime
- No external script to manage
- Built-in interruption (Esc / kill)

For overnight or unattended grinding, use the `/schedule` variant — it's
the closest thing to true bash Ralph here, since each fire is a fresh
remote agent (real fresh context, not a subagent trick).

## The trick: subagents = fresh context

`/loop` keeps you in **one** Claude Code session, so context normally
accumulates across iterations. Ralph's "fresh context per ticket"
property is preserved by **delegating ticket implementation to a
subagent** via the `Agent` tool. The subagent runs in its own context
window and returns only a structured summary. The parent (loop driver)
never sees the subagent's intermediate work — file reads, debugging
dead-ends, tool errors — only the digest.

This is the same architectural move that intent-driven KV cache eviction
would formalize at the cache layer: *isolate noisy work, return only the
digest*. Subagents are the practical approximation today.

## Run the in-session variant

In Claude Code:

```
/loop Read claude-native/LOOP_PROMPT.md and follow it. Re-read it each
iteration in case it changed. Self-pace via ScheduleWakeup.
```

(Omitting an interval makes the loop self-paced — Claude calls
`ScheduleWakeup` between iterations and decides cadence based on
progress.)

The loop ends when `STATUS` contains `DONE` (all tickets shipped) or
`STOP` (kill switch — `echo STOP > claude-native/STATUS` from any
terminal).

## Run the background variant

Use the `/schedule` skill to register a routine that runs the prompt in
`SCHEDULE_PROMPT.md` on a cron schedule. Suggested invocation pattern:

```
/schedule
```

Then, when prompted, give it the contents of `SCHEDULE_PROMPT.md` and a
cron expression like `*/30 * * * *` (every 30 minutes). Manage with
`/schedule list` and `/schedule delete`.

Each fire is a fresh remote agent doing one ticket. PRs / commits
accumulate while you sleep.

## Files

| File | Role |
|---|---|
| `LOOP_PROMPT.md`     | Prompt the `/loop` driver re-reads each iteration |
| `SCHEDULE_PROMPT.md` | Prompt for `/schedule`-driven cron fires |
| `SPEC.md`            | What we're building (stable) |
| `TODO.md`            | Task list, edited each iteration |
| `NOTES.md`           | Cross-iteration memory: decisions, gotchas, blockers |
| `STATUS`             | Single-token state (`DONE` / `STOP` / blank) |

## How it compares

| | `simple/` | `claude-native/` (loop) | `claude-native/` (schedule) |
|---|---|---|---|
| Outer loop | bash `while :` | `/loop` self-paced | `/schedule` cron |
| Process per iter | new `claude` subprocess | same session | new remote agent |
| Fresh context | yes (process-level) | yes (subagent delegation) | yes (remote agent) |
| Lives in | terminal | chat | scheduled-routine list |
| Best for | learning the pattern | active interactive grinding | overnight / unattended |
