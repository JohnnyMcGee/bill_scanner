"""OCR the X-axis: month abbreviation per bar plus corner year markers.

Real implementation walks bars left-to-right starting from the bottom-left
corner year, incrementing on Dec→Jan wraps. The bottom-right corner year
is used as a validation check, not the source of truth.
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import List

from bill_scanner.chart_locator import BoundingBox, LocatedChart


@dataclass(frozen=True)
class BarLabel:
    bar_index: int
    month_abbrev: str  # e.g. "APR"
    year: int


_STUB_LABELS = [
    ("APR", 2024),
    ("JUN", 2024),
    ("AUG", 2024),
    ("OCT", 2024),
    ("DEC", 2024),
    ("FEB", 2025),
    ("APR", 2025),
    ("JUN", 2025),
    ("AUG", 2025),
    ("OCT", 2025),
    ("DEC", 2025),
    ("FEB", 2026),
]


def label_time_axis(chart: LocatedChart, x_axis_region: BoundingBox) -> List[BarLabel]:
    """Return one (month, year) label per bar.

    Stub: returns a hardcoded sequence covering two years of bi-monthly
    cycles. Must align with the bar count from [[bar_extractor]].
    """
    return [
        BarLabel(bar_index=i, month_abbrev=month, year=year)
        for i, (month, year) in enumerate(_STUB_LABELS)
    ]
