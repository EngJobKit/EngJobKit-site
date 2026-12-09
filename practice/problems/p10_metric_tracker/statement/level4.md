- `set_retention(timestamp, metric, retention) -> bool` limits how long a metric's events are kept. From now on an event is discarded for good as soon as it is `retention` or more time units old, and events already that old are discarded at once. Returns `False` if `retention <= 0`. The metric need not have any events yet, and a new setting replaces the old one.
- `record_unique(timestamp, event_id, metric, value) -> bool` is `record` for sources that may send an event twice. Returns `False`, recording nothing, if `event_id` has been used by `record_unique` before, for any metric, even if that event has since been discarded. Otherwise records the event and returns `True`.

A discarded event is gone: no query sees it, `record`'s returned number no longer includes it, and a longer retention set later doesn't bring it back.

Changed behaviour: `record_at` returns `False`, recording nothing, for an event that is already too old to be kept.
