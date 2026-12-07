"""Camera stream contracts for future OpenCV-backed implementations."""

from typing import Protocol, Sequence

from src.domain.models import Frame


class VideoSource(Protocol):
    """Contract for one camera or video source."""

    @property
    def camera_id(self) -> str:
        """Stable identifier for this configured source."""

    def read(self) -> Frame | None:
        """Read a frame, or return ``None`` when the source has ended."""

    def close(self) -> None:
        """Release resources held by the source."""


class StreamManager(Protocol):
    """Contract for managing multiple configured camera sources."""

    def sources(self) -> Sequence[VideoSource]:
        """Return the active sources managed by this implementation."""
