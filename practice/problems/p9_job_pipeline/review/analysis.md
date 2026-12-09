The crux is separating what happens inside a stage from when the stage starts. Levels 2 and 3 change only the first, Level 4 only the second.

## Approach

Each stage holds a kind of work, uniform or mixed, that answers two questions: `duration(workers)` and `done_by(workers, elapsed)`. The pipeline computes each stage's start from the stages it waits for, then asks each one what is done by the deadline.

**Data model.** `stages: dict[name, Stage(work, after, workers)]`, where the dict keeps the order added. `work` is `UniformWork(jobs, job_time)` or `MixedWork(durations)`.

## How the crux is handled

- Uniform stages use arithmetic: `ceil(jobs / workers) * job_time` for the duration, and `min(jobs, elapsed // job_time * workers)` for progress. 10^9 jobs cost the same as 10.
- Mixed stages are an event simulation with a min-heap of free times. The heap holds at most one entry per job, so a billion workers don't matter.
- `add_stage` records "waits for the previous stage" from the start, so Level 4 replaces a list instead of adding a second scheduling mode.
- `set_dependencies` checks, before writing, that none of the new stages already waits for `name`.

## Complexity

With `S` stages, `J` mixed jobs and `W` workers: a mixed stage is O(J log min(W, J)). `total_time` and `jobs_completed` visit every stage and dependency once, plus the mixed simulations. The cycle check is O(S + E).

## Common mistakes

- Looping over identical jobs, which times out on large stages.
- `elapsed * workers // job_time`, which lets workers share one job.
- Handing mixed jobs out round-robin instead of to whoever is free first.
- Stopping the count at the first unfinished job in a mixed stage.
- Multiplying 32-bit numbers in Java or C++ before widening them.

## Key snippet

```python
def _finish_times(self, workers):
    free = [0] * min(workers, len(self.durations))  # when each worker is next free
    finishes = []
    for duration in self.durations:
        end = free[0] + duration
        heapq.heapreplace(free, end)  # the earliest-free worker takes the job
        finishes.append(end)
    return finishes
```

Remember: a heap of free times is the whole scheduler, and the stage ends at the maximum, not the last.
