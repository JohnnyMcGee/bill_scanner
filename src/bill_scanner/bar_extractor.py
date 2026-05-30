"""Find each bar in the chart and measure its top edge.

Real implementation will threshold the bar colors and scan column-wise
from the baseline up. Stacked tiers are flattened — only the top of the
stack matters.
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import List

from bill_scanner.chart_locator import BoundingBox, LocatedChart


@dataclass(frozen=True)
class Bar:
    bar_index: int
    x_center_px: int
    top_y_px: int


def extract_bars(chart: LocatedChart, plot_area: BoundingBox) -> List[Bar]:
    """Return bars ordered left-to-right.

    Stub: returns a hardcoded set sized to match the walking-skeleton
    output of [[cycle_assembler]].
    """
    return [Bar(bar_index=i, x_center_px=0, top_y_px=0) for i in range(12)]
