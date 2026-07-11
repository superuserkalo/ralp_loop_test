# Ralph Loop Reference

Two reference implementations of a Ralph-style autonomous coding loop:

- **[`simple/`](./simple/)** — the smallest version that actually works.
  ~10 lines of bash.
- **[`claude-native/`](./claude-native/)** — driven by Claude Code's
  built-in primitives (`/loop`, `/schedule`, `ScheduleWakeup`,
  subagents) instead of an external bash script. Two variants in one
  folder: an interactive `/loop` heartbeat that delegates ticket work to
  subagents, and a `/schedule`-fired background variant for overnight
  grinding.

Read **[`PRINCIPLES.md`](./PRINCIPLES.md)** first if you want the
"why" — it distills what makes Ralph loops work and what makes them
fail across both implementations.

Both work the same way: each iteration sees fresh context, reads
`SPEC.md` and `TODO.md` from disk, completes **one task**, marks it
done, and exits. The filesystem is the agent's only memory.

Both target the same toy project (a tiny Python calculator) so you
can compare the loops without comparing specs.

## Try it

```sh
# Bash, smallest:
cd simple && ./loop.sh

# Inside Claude Code (the in-session variant):
/loop Read claude-native/LOOP_PROMPT.md and follow it. Self-pace via ScheduleWakeup.
```

## How they differ

| | `simple/` | `claude-native/` |
|---|---|---|
| Driver | bash `while :` | `/loop` or `/schedule` |
| Process per iter | new `claude` subprocess | same session (subagent) or new remote agent |
| Lives in | terminal | chat / scheduled-routines |
| Portable | yes | Claude Code only |
| Best for | learning the pattern | interactive grinding / overnight cron |

## Prerequisites

- `claude` CLI installed and authenticated
- `bash` (for `simple/`)
- Claude Code with the `loop` and/or `schedule` skills available (for
  `claude-native/`)

## What to read first

1. `PRINCIPLES.md` — the conceptual ground.
2. `simple/loop.sh` — the whole pattern in 10 lines. The idea lives in
   the loop, not the prompt.
3. `claude-native/README.md` — how the same pattern looks when you swap
   the bash outer loop for Claude Code's own primitives, and how
   **subagent delegation** recovers the fresh-context property inside a
   single chat session.
