"""Worker position estimation interface."""

from typing import Protocol, Sequence

from src.domain.models import Frame, TrackedWorker, WorkerPosition


class PositionEstimator(Protocol):
    """Contract for converting tracked workers to site positions."""

    def estimate(
        self, frame: Frame, workers: Sequence[TrackedWorker]
    ) -> Sequence[WorkerPosition]:
        """Estimate positions in a documented coordinate system."""
