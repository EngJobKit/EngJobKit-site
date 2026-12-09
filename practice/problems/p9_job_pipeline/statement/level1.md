Build a planner for a pipeline of job stages. The pipeline starts at time 0 and its stages run one at a time, in the order they were added. A stage has one worker, who does its jobs one after another.

`time_limit` is a moment on the pipeline's own clock, which has nothing to do with `timestamp`. Asking a question runs nothing and changes nothing.

- `add_stage(timestamp, name, jobs, job_time) -> bool` appends a stage of `jobs` identical jobs that each take `job_time` time units. Returns `False` if the stage exists, `jobs < 0` or `job_time <= 0`.
- `jobs_completed(timestamp, time_limit) -> int` returns how many jobs are finished by `time_limit` (`>= 0`). A job that ends exactly at `time_limit` counts. A job still in progress doesn't.
- `total_time(timestamp) -> int` returns when the last job finishes, or `0` with no stages.

For example, with a stage of 4 jobs of 3 units and then one of 10 jobs of 1 unit, `jobs_completed` by time 14 is 6.

A stage can have up to 10^9 jobs, and times and counts can exceed 32 bits.
