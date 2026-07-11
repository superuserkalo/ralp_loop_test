# tiny-calc

A minimal command-line calculator in Python. Takes a single expression as an argument, evaluates it with a hand-written recursive-descent parser (no `eval()`), and prints the result.

## Usage

```bash
python3 tiny_calc.py "<expression>"
```

The expression must be passed as a single `argv[1]`. Supported tokens:

- Operators: `+`, `-`, `*`, `/`
- Parentheses: `(`, `)`
- Integers and floats
- Unary `+` / `-`
- Whitespace inside the expression is tolerated

Output formatting: integer results print without a decimal (`4/2` -> `2`). Floats with a non-zero fractional part print naturally (`10/4` -> `2.5`).

## Examples

Basic arithmetic:

```bash
$ python3 tiny_calc.py "1+2"
3
```

Operator precedence (`*` binds tighter than `+`):

```bash
$ python3 tiny_calc.py "2+3*4"
14
```

Parentheses override precedence:

```bash
$ python3 tiny_calc.py "(1+2)*3"
9
```

Floats:

```bash
$ python3 tiny_calc.py "1.5+2.5"
4
```

Division — integer-valued result prints as an integer:

```bash
$ python3 tiny_calc.py "4/2"
2
```

Division — non-integer result prints as a float:

```bash
$ python3 tiny_calc.py "10/4"
2.5
```

Unary minus:

```bash
$ python3 tiny_calc.py "-5+3"
-2
```

Malformed input goes to stderr with exit 1:

```bash
$ python3 tiny_calc.py "2++"
error
$ echo $?
1
```

Division by zero is treated as invalid input:

```bash
$ python3 tiny_calc.py "1/0"
error
$ echo $?
1
```

Missing argument prints usage to stderr with exit 2:

```bash
$ python3 tiny_calc.py
usage: tiny_calc.py <expression>
$ echo $?
2
```

Note: an empty-string argument (`python3 tiny_calc.py ""`) takes the **error** path (exit 1), not the missing-argument path.

## Exit codes

| Code | Meaning                       | Output                                       |
|------|-------------------------------|----------------------------------------------|
| 0    | Success                       | Result to stdout                             |
| 1    | Invalid input                 | `error` to stderr                            |
| 2    | Missing argument              | `usage: tiny_calc.py <expression>` to stderr |

## Testing

The test suite lives in `tests/test_tiny_calc.py` (14 pytest cases).

On hosts with Homebrew Python and PEP 668 (e.g. recent macOS with Python 3.12+), a plain `pip install pytest` against the system interpreter is rejected as an externally-managed environment. Use a virtualenv:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install pytest
pytest
```

Or, if you already have pytest available:

```bash
python3 -m pytest tests/
```
