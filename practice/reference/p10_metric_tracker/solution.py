"""Reference solution for Problem 10: Rolling-window metrics."""

from __future__ import annotations

from bisect import bisect_right, insort
from operator import itemgetter

# Design in brief
# ---------------
# - Each metric keeps (event_time, value) sorted by event time, so any window is a suffix found
#   by binary search. Queries only read: a short window must not remove anything.
# - Retention is the one thing that deletes. Every access goes through _held, which first drops
#   what has expired, so expiry can be lazy without anyone being able to tell.
# - Ids for record_unique are kept apart from the events, so they outlive them.

WHEN = itemgetter(0)  # the event time of an (event_time, value) pair


class MetricTracker:
    def __init__(self) -> None:
        self.events: dict[str, list[tuple[int, int]]] = {}  # sorted by event time
        self.retention: dict[str, int] = {}
        self.seen_ids: set[str] = set()

    # -- helpers ------------------------------------------------------------------------
    def _held(self, metric: str, now: int) -> list[tuple[int, int]]:
        """The metric's events that still exist at `now`, oldest first."""
        events = self.events.get(metric, [])
        keep = self.retention.get(metric)
        if keep is not None:
            # Retention is exclusive at the cutoff: discard events at or before now - keep.
            # Since the list is sorted, binary search finds the expired prefix in one step.
            del events[: bisect_right(events, now - keep, key=WHEN)]
        return events

    def _values(self, metric: str, now: int, window: int) -> list[int]:
        events = self._held(metric, now)
        # The query window is (now - window, now]; exclude an event exactly on its left edge.
        start = bisect_right(events, now - window, key=WHEN)
        return [value for _, value in events[start:]]

    def _insert(self, metric: str, event_time: int, value: int) -> None:
        # insort keeps the order when a late event belongs in the middle.
        insort(self.events.setdefault(metric, []), (event_time, value), key=WHEN)

    # -- Level 1 ------------------------------------------------------------------------
    def record(self, timestamp: int, metric: str, value: int) -> int:
        """Record an event now; return how many events are held for the metric."""
        self._insert(metric, timestamp, value)
        return len(self._held(metric, timestamp))

    def count(self, timestamp: int, metric: str, window: int) -> int:
        """Return how many of the metric's events are in the window."""
        return len(self._values(metric, timestamp, window))

    def average(self, timestamp: int, metric: str, window: int) -> int | None:
        """Return the mean value in the window, rounded down, or None if it is empty."""
        values = self._values(metric, timestamp, window)
        return sum(values) // len(values) if values else None

    # -- Level 2 ------------------------------------------------------------------------
    def minimum(self, timestamp: int, metric: str, window: int) -> int | None:
        """Return the smallest value in the window, or None if it is empty."""
        return min(self._values(metric, timestamp, window), default=None)

    def maximum(self, timestamp: int, metric: str, window: int) -> int | None:
        """Return the largest value in the window, or None if it is empty."""
        return max(self._values(metric, timestamp, window), default=None)

    def top_metrics(self, timestamp: int, n: int, window: int) -> str:
        """Return up to n busiest metrics as "api(3), db(1)", most events first, then name."""
        counts = ((len(self._values(m, timestamp, window)), m) for m in self.events)
        ranked = sorted((-total, metric) for total, metric in counts if total)
        return ", ".join(f"{metric}({-negated})" for negated, metric in ranked[:n])

    # -- Level 3 ------------------------------------------------------------------------
    def percentile(self, timestamp: int, metric: str, window: int, p: int) -> int | None:
        """Return the nearest-rank pth percentile in the window, or None."""
        values = sorted(self._values(metric, timestamp, window))
        if not values or not 1 <= p <= 100:
            return None
        rank = (p * len(values) + 99) // 100  # ceil(p * k / 100) without floats
        return values[rank - 1]  # ranks count from 1

    def record_at(self, timestamp: int, metric: str, event_time: int, value: int) -> bool:
        """Record an event that happened at event_time; return False if it can't be kept."""
        keep = self.retention.get(metric)
        # Reject future events and events that would be expired immediately on the next read.
        if event_time > timestamp or (keep is not None and event_time <= timestamp - keep):
            return False
        self._insert(metric, event_time, value)
        return True

    # -- Level 4 ------------------------------------------------------------------------
    def set_retention(self, timestamp: int, metric: str, retention: int) -> bool:
        """Discard events once they are retention old; return False if retention <= 0."""
        if retention <= 0:
            return False
        # Apply the OLD setting up to now first: what expired under it must not come back
        # just because the new one is longer.
        self._held(metric, timestamp)
        self.retention[metric] = retention
        self._held(metric, timestamp)
        return True

    def record_unique(self, timestamp: int, event_id: str, metric: str, value: int) -> bool:
        """Record an event unless event_id was already used; return whether it was recorded."""
        if event_id in self.seen_ids:
            return False
        # Keep IDs independently of retained events: expiry must not make an ID reusable.
        self.seen_ids.add(event_id)
        self.record(timestamp, metric, value)
        return True
