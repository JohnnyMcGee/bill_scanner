"""bill-scanner CLI: image path in, JSON to stdout."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from bill_scanner.pipeline import extract_cycles


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="bill-scanner",
        description=(
            "Extract per-cycle kWh totals from an LADWP bill photo and print "
            "them to stdout as a JSON list of {cycle, kwh} objects."
        ),
    )
    parser.add_argument(
        "image_path",
        type=Path,
        help="Path to a phone photo of the LADWP bill page containing the Usage History chart.",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    args = _build_parser().parse_args(argv)

    if not args.image_path.exists():
        print(f"bill-scanner: image not found: {args.image_path}", file=sys.stderr)
        return 2

    entries = extract_cycles(args.image_path)
    json.dump(entries, sys.stdout)
    sys.stdout.write("\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
