# Ralph Loop — Simple

The smallest version that actually works. ~10 lines of bash.

## How it works

`loop.sh` is a `while :` that calls `claude -p` with the contents of
`PROMPT.md`. Each invocation is a **fresh Claude session** — no memory
across iterations. The agent rebuilds context every time by reading
`SPEC.md` (the goal) and `TODO.md` (what's left).

The agent does one task per iteration, marks it done, and exits. The
outer loop then fires the next iteration.

## Run it

```sh
./loop.sh
```

The loop exits when `STATUS` contains `DONE`.

## Stop it

Either Ctrl-C, or write `STOP` into `STATUS`:

```sh
echo STOP > STATUS
```

## Files

| File | Role |
|---|---|
| `loop.sh`    | The outer loop |
| `PROMPT.md`  | The agent's instructions, read every iteration |
| `SPEC.md`    | What we're building (stable) |
| `TODO.md`    | Task list, edited by the agent |
| `STATUS`     | Single-token state file (`DONE` / `STOP` / blank) |

## What to read first

`loop.sh`. The whole idea fits in 10 lines. Everything else is content
the agent reads — the loop itself is the pattern.
