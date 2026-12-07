"""Restricted-zone evaluation interface."""

from typing import Protocol, Sequence

from src.domain.models import WorkerPosition, ZoneEvent


class ZoneMonitor(Protocol):
    """Contract for checking positions against configured restricted zones."""

    def evaluate(
        self, positions: Sequence[WorkerPosition]
    ) -> Sequence[ZoneEvent]:
        """Return zone-entry or zone-exit events for the current positions."""
