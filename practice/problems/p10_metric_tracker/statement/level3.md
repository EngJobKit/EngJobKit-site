- `percentile(timestamp, metric, window, p) -> int | None` returns the `p`th percentile by the nearest-rank method. Sort the window's values ascending and take the one at position `p * k / 100`, rounded up and counting from 1, where `k` is the number of values. Returns `None` if there are no events, or `p` is outside 1 to 100.
- `record_at(timestamp, metric, event_time, value) -> bool` records an event that happened at `event_time` but is only reported now. Returns `False`, recording nothing, if `event_time` is later than `timestamp`.

Windows go by when an event happened, not when it was reported.
