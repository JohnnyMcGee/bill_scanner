"""Locate the Usage History chart on a full-page bill photo.

Real implementation will OCR-sweep for the title text `USAGE HISTORY` and
crop a region of fixed relative geometry around that anchor.
"""
from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Any


@dataclass(frozen=True)
class BoundingBox:
    top: int
    left: int
    bottom: int
    right: int


@dataclass(frozen=True)
class LocatedChart:
    """Cropped chart image plus its bbox in the original photo."""

    image: Any  # numpy.ndarray once real CV lands
    bbox: BoundingBox


def locate_chart(image_path: Path) -> LocatedChart:
    """Return the cropped chart and its location in the source photo.

    Stub: returns a placeholder so downstream stages can be wired up.
    """
    return LocatedChart(
        image=_StubImage(source=image_path),
        bbox=BoundingBox(top=0, left=0, bottom=0, right=0),
    )


@dataclass(frozen=True)
class _StubImage:
    source: Path
