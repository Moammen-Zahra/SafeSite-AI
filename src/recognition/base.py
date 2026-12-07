"""Worker identity recognition interface."""

from typing import Protocol

from src.domain.models import Frame, TrackedWorker


class WorkerRecognizer(Protocol):
    """Contract for identifying a tracked worker when authorized."""

    def identify(self, frame: Frame, worker: TrackedWorker) -> str | None:
        """Return a known worker ID or ``None`` when no identity is available."""
