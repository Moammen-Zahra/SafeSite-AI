"""Shared values passed between video and AI component interfaces."""

from dataclasses import dataclass
from datetime import datetime
import math
from typing import Any


@dataclass(frozen=True)
class Frame:
    """A captured image with its camera identity and capture time."""

    camera_id: str
    captured_at: datetime
    image: Any


@dataclass(frozen=True)
class Detection:
    """An object detection using pixel-space ``(x1, y1, x2, y2)`` coordinates."""

    bounding_box: tuple[float, float, float, float]
    label: str
    confidence: float

    def __post_init__(self) -> None:
        """Reject malformed boxes and confidence values at the interface edge."""
        x1, y1, x2, y2 = self.bounding_box
        if not all(math.isfinite(value) for value in (x1, y1, x2, y2)):
            raise ValueError("bounding_box coordinates must be finite")
        if x2 <= x1 or y2 <= y1:
            raise ValueError("bounding_box must have positive width and height")
        if not math.isfinite(self.confidence) or not 0.0 <= self.confidence <= 1.0:
            raise ValueError("confidence must be finite and between 0.0 and 1.0")


@dataclass(frozen=True)
class TrackedWorker:
    """A detected worker associated with a camera-local tracking identifier."""

    track_id: str
    detection: Detection


@dataclass(frozen=True)
class WorkerPosition:
    """A worker position in a named coordinate system."""

    track_id: str
    x: float
    y: float
    coordinate_system: str = "image"


@dataclass(frozen=True)
class ZoneEvent:
    """A restricted-zone transition associated with a tracked worker."""

    track_id: str
    zone_id: str
    entered: bool
    occurred_at: datetime
