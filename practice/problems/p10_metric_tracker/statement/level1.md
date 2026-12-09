Build a tracker for named metrics, such as request latencies. Each event has a metric, an integer value from 0 to 10^9 and the time it happened.

A query's `window` (always `> 0`) covers the last `window` time units: the events that happened after `timestamp - window`, up to and including `timestamp`. An event exactly `window` units old is outside it.

- `record(timestamp, metric, value) -> int` records an event that happens now. Returns how many events the tracker holds for that metric.
- `count(timestamp, metric, window) -> int` returns how many of the metric's events are in the window, which is `0` for an unknown metric.
- `average(timestamp, metric, window) -> int | None` returns the mean value of those events, rounded down. Returns `None` if there are none.
