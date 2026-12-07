"""Detection interface for PPE and people."""

from typing import Protocol, Sequence

from src.domain.models import Detection, Frame


class Detector(Protocol):
    """Contract for an object detector; no model implementation is included."""

    def detect(self, frame: Frame) -> Sequence[Detection]:
        """Return detections for one frame."""
