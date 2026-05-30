"""Combine bar positions + calibration + labels into the final JSON list.

Pure data transform, no I/O.
"""
from __future__ import annotations

from typing import List, Sequence, TypedDict

from bill_scanner.axis_calibrator import Calibration
from bill_scanner.bar_extractor import Bar
from bill_scanner.time_axis_labeler import BarLabel


class CycleEntry(TypedDict):
    cycle: str  # "YYYY-MM"
    kwh: int


_MONTH_NUMBER = {
    "JAN": 1, "FEB": 2, "MAR": 3, "APR": 4, "MAY": 5, "JUN": 6,
    "JUL": 7, "AUG": 8, "SEP": 9, "OCT": 10, "NOV": 11, "DEC": 12,
}

# Hardcoded placeholder totals — one per bar in [[time_axis_labeler]]'s stub
# sequence. Replaced by real measurements once [[axis_calibrator]] and
# [[bar_extractor]] are wired to actual pixels.
_STUB_KWH = [1612, 1880, 2104, 1750, 1420, 1180, 1655, 1902, 2210, 1798, 1390, 1245]


def assemble_cycles(
    bars: Sequence[Bar],
    calibration: Calibration,
    labels: Sequence[BarLabel],
) -> List[CycleEntry]:
    if len(bars) != len(labels):
        raise ValueError(
            f"bar/label count mismatch: {len(bars)} bars vs {len(labels)} labels"
        )

    entries: List[CycleEntry] = []
    for bar, label in zip(bars, labels):
        kwh = _STUB_KWH[bar.bar_index] if bar.bar_index < len(_STUB_KWH) else 0
        entries.append(
            {
                "cycle": f"{label.year:04d}-{_MONTH_NUMBER[label.month_abbrev]:02d}",
                "kwh": kwh,
            }
        )
    return entries
