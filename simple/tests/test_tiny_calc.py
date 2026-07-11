import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from tiny_calc import evaluate  # noqa: E402

SCRIPT = ROOT / "tiny_calc.py"


def run_cli(expr):
    return subprocess.run(
        [sys.executable, str(SCRIPT), expr],
        capture_output=True,
        text=True,
    )


def test_addition():
    assert evaluate("1 + 2") == 3


def test_subtraction():
    assert evaluate("10 - 4") == 6


def test_multiplication():
    assert evaluate("3 * 4") == 12


def test_division():
    assert evaluate("8 / 2") == 4


def test_precedence():
    assert evaluate("2 + 3 * 4") == 14


def test_parentheses():
    assert evaluate("(2 + 3) * 4") == 20


def test_floats():
    assert evaluate("1.5 + 2.5") == 4.0


def test_unary_minus():
    assert evaluate("-3 + 5") == 2


def test_nested_parentheses():
    assert evaluate("((1 + 2) * (3 + 4))") == 21


def test_cli_valid():
    result = run_cli("2 + 3")
    assert result.returncode == 0
    assert result.stdout.strip() == "5"


def test_cli_invalid_syntax():
    result = run_cli("2 +")
    assert result.returncode == 1
    assert result.stderr.strip() == "error"


def test_cli_division_by_zero():
    result = run_cli("1 / 0")
    assert result.returncode == 1
    assert result.stderr.strip() == "error"


def test_cli_unexpected_character():
    result = run_cli("2 & 3")
    assert result.returncode == 1
    assert result.stderr.strip() == "error"
