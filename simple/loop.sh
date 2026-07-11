#!/usr/bin/env bash
# Minimal Ralph loop. Each iteration is a fresh Claude session.
# State lives in files; the agent has no memory across iterations.

set -u
cd "$(dirname "$0")"

while :; do
  case "$(cat STATUS 2>/dev/null)" in
    *DONE*) echo "DONE";    exit 0 ;;
    *STOP*) echo "STOPPED"; exit 0 ;;
  esac

  claude -p "$(cat PROMPT.md)" --dangerously-skip-permissions
done
