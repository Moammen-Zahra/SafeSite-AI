"""Unified monitoring pipeline interface."""

from typing import Protocol, Sequence

from src.domain.models import Frame, ZoneEvent


class MonitoringPipeline(Protocol):
    """Contract for orchestrating the detection-to-zone processing flow."""

    def process_frame(self, frame: Frame) -> Sequence[ZoneEvent]:
        """Process one frame and return resulting safety-zone events."""
