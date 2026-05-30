"""Calibrate the Y axis: map pixel rows to kWh values.

Real implementation will OCR the Y-axis tick labels and fit a linear
mapping between tick-label pixel positions and their kWh values.
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Callable

from bill_scanner.chart_locator import BoundingBox, LocatedChart


@dataclass(frozen=True)
class Calibration:
    """Maps a pixel Y position to a kWh value, plus the plot-area bbox."""

    pixel_to_kwh: Callable[[int], float]
    plot_area: BoundingBox


def calibrate_axis(chart: LocatedChart) -> Calibration:
    """Return a calibration for the given chart image.

    Stub: returns a degenerate mapping that always yields 0.
    """
    return Calibration(
        pixel_to_kwh=lambda _pixel_y: 0.0,
        plot_area=BoundingBox(top=0, left=0, bottom=0, right=0),
    )
