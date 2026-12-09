- `add_mixed_stage(timestamp, name, durations) -> bool` appends a stage whose jobs take different times: `durations` is a `list[int]` with one entry per job, and may be empty. Returns `False` if the stage exists or any duration is `<= 0`.
- `add_job(timestamp, name, duration) -> bool` adds a job to the end of a mixed stage's list. Returns `False` for a missing stage, a stage made with `add_stage`, or `duration <= 0`.

In a mixed stage the jobs are handed out in list order: whenever a worker is free, that worker takes the next job. A job that starts later can finish before one that started earlier.

Mixed stages work with every earlier method. A stage can have far more workers than jobs.
