"""Tracking interface for associating detections across frames."""

from typing import Protocol, Sequence

from src.domain.models import Detection, Frame, TrackedWorker


class WorkerTracker(Protocol):
    """Contract for a tracker that maintains camera-local worker IDs."""

    def update(
        self, frame: Frame, detections: Sequence[Detection]
    ) -> Sequence[TrackedWorker]:
        """Associate current detections with tracks."""
