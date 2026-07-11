# Project: tiny-calc

A minimal command-line calculator in Python.

## Requirements

- Single entry point: `tiny_calc.py`
- Usage: `python tiny_calc.py "<expression>"`
- Supports `+`, `-`, `*`, `/`, parentheses, integers, and floats
- Honors standard operator precedence
- Valid input: print result to stdout, exit 0
- Invalid input: print `error` to stderr, exit 1
- Missing argument: print usage to stderr, exit 2

## Out of scope

Variables, named functions, any input source other than `argv[1]`.
