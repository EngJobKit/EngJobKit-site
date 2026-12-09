- `set_workers(timestamp, name, workers) -> bool` sets how many workers a stage has. New stages have 1. Returns `False` for a missing stage or `workers <= 0`.
- `slowest_stages(timestamp, n) -> str` returns up to `n` stages that take longest, from their first job starting to their last one finishing, as `"build(12), test(10)"`: longest first, ties by name ascending. Returns `""` with no stages.

The workers of a stage work in parallel. Each job is done by one worker from start to end, and a worker does one job at a time. The next stage still starts only when every job of this one is done.
