"""Top-level pipeline: image path in, cycle list out."""
from __future__ import annotations

from pathlib import Path
from typing import List

from bill_scanner.axis_calibrator import calibrate_axis
from bill_scanner.bar_extractor import extract_bars
from bill_scanner.chart_locator import locate_chart
from bill_scanner.cycle_assembler import CycleEntry, assemble_cycles
from bill_scanner.time_axis_labeler import label_time_axis


def extract_cycles(image_path: Path) -> List[CycleEntry]:
    chart = locate_chart(image_path)
    calibration = calibrate_axis(chart)
    bars = extract_bars(chart, calibration.plot_area)
    labels = label_time_axis(chart, calibration.plot_area)
    return assemble_cycles(bars, calibration, labels)
