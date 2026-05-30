"""End-to-end shape contract for the bill-scanner CLI.

This is the only test for the walking skeleton: invokes the installed CLI
against the sample bill photo and asserts the JSON schema. Values are not
asserted yet — that follows once the real CV pipeline is in.
"""
from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parent.parent
SAMPLE_IMAGE = REPO_ROOT / "bill-example.jpg"
CYCLE_RE = re.compile(r"^\d{4}-(0[1-9]|1[0-2])$")


@pytest.fixture(scope="module")
def cli_output() -> list[dict]:
    if not SAMPLE_IMAGE.exists():
        pytest.fail(f"sample image missing at {SAMPLE_IMAGE}")

    result = subprocess.run(
        [sys.executable, "-m", "bill_scanner.cli", str(SAMPLE_IMAGE)],
        capture_output=True,
        text=True,
        cwd=REPO_ROOT,
        env={"PYTHONPATH": str(REPO_ROOT / "src"), "PATH": ""},
        check=False,
    )
    assert result.returncode == 0, (
        f"CLI failed (exit {result.returncode}): {result.stderr}"
    )
    return json.loads(result.stdout)


def test_output_is_a_list(cli_output):
    assert isinstance(cli_output, list)
    assert len(cli_output) > 0, "expected at least one cycle"


def test_each_entry_has_cycle_and_kwh(cli_output):
    for entry in cli_output:
        assert isinstance(entry, dict)
        assert set(entry.keys()) == {"cycle", "kwh"}


def test_cycle_matches_yyyy_mm(cli_output):
    for entry in cli_output:
        assert CYCLE_RE.match(entry["cycle"]), f"bad cycle key: {entry['cycle']!r}"


def test_kwh_is_positive_int(cli_output):
    for entry in cli_output:
        assert isinstance(entry["kwh"], int) and not isinstance(entry["kwh"], bool)
        assert entry["kwh"] > 0
