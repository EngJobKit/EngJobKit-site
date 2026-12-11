"""Reference solution for Problem 9: Job pipeline scheduler."""

from __future__ import annotations

import heapq
from dataclasses import dataclass

# Design in brief
# ---------------
# - Two separate concerns. A stage's WORK knows how long it takes and how many of its jobs are
#   done after a given time. The PIPELINE only decides when each stage starts.
# - Identical jobs are arithmetic (waves of `workers` jobs), never a loop: there can be 10^9.
# - Uneven jobs are simulated with a min-heap of the times at which workers become free.
# - Every stage records what it waits for from the start (the previous stage), so dependencies
#   later just replace that list.


@dataclass
class UniformWork:
    jobs: int
    job_time: int

    def duration(self, workers: int) -> int:
        waves = (self.jobs + workers - 1) // workers  # ceiling division, without floats
        return waves * self.job_time

    def done_by(self, workers: int, elapsed: int) -> int:
        # Only whole waves finish: a job can't be split between workers.
        return min(self.jobs, elapsed // self.job_time * workers)


@dataclass
class MixedWork:
    durations: list[int]

    def _finish_times(self, workers: int) -> list[int]:
        # Workers beyond the number of jobs would never get one, so don't make room for them.
        free = [0] * min(workers, len(self.durations))  # when each worker is next free
        finishes = []
        for duration in self.durations:
            end = free[0] + duration
            heapq.heapreplace(free, end)  # the heap root is the earliest-free worker
            finishes.append(end)
        return finishes

    def duration(self, workers: int) -> int:
        # The maximum: the last job handed out is not always the last to finish.
        return max(self._finish_times(workers), default=0)

    def done_by(self, workers: int, elapsed: int) -> int:
        # Jobs are assigned in input order, not finish order, so count each finish independently.
        return sum(end <= elapsed for end in self._finish_times(workers))


@dataclass
class Stage:
    work: UniformWork | MixedWork
    after: list[str]  # the stages that must finish before this one starts
    workers: int = 1


class JobPipeline:
    def __init__(self) -> None:
        self.stages: dict[str, Stage] = {}  # a dict keeps the order the stages were added

    # -- helpers ------------------------------------------------------------------------
    def _append(self, name: str, work: UniformWork | MixedWork) -> None:
        previous = next(reversed(self.stages), None)
        self.stages[name] = Stage(work, [] if previous is None else [previous])

    def _schedule(self) -> dict[str, tuple[int, int]]:
        """(start, end) of every stage: each starts when the last stage it waits for ends."""
        times: dict[str, tuple[int, int]] = {}

        def visit(name: str) -> int:
            if name not in times:
                stage = self.stages[name]
                # Dependencies are acyclic (set_dependencies rejects loops), so this memoized
                # walk can calculate each stage once, after calculating all its prerequisites.
                start = max((visit(other) for other in stage.after), default=0)
                times[name] = (start, start + stage.work.duration(stage.workers))
            return times[name][1]

        for name in self.stages:
            visit(name)
        return times

    def _waits_for(self, start: str, target: str) -> bool:
        """Whether `start` is `target`, or waits for it directly or through others."""
        seen: set[str] = set()
        stack = [start]
        while stack:
            name = stack.pop()
            if name == target:
                return True
            if name not in seen:
                seen.add(name)
                stack.extend(self.stages[name].after)
        return False

    # -- Level 1 ------------------------------------------------------------------------
    def add_stage(self, timestamp: int, name: str, jobs: int, job_time: int) -> bool:
        """Append a stage of identical jobs; return False if it exists or a number is invalid."""
        if name in self.stages or jobs < 0 or job_time <= 0:
            return False
        self._append(name, UniformWork(jobs, job_time))
        return True

    def jobs_completed(self, timestamp: int, time_limit: int) -> int:
        """Return how many jobs are finished by time_limit."""
        times = self._schedule()
        return sum(
            stage.work.done_by(stage.workers, max(0, time_limit - times[name][0]))
            for name, stage in self.stages.items()
        )

    def total_time(self, timestamp: int) -> int:
        """Return when the last job finishes, or 0 with no stages."""
        return max((end for _, end in self._schedule().values()), default=0)

    # -- Level 2 ------------------------------------------------------------------------
    def set_workers(self, timestamp: int, name: str, workers: int) -> bool:
        """Set a stage's worker count; return False for a missing stage or workers <= 0."""
        stage = self.stages.get(name)
        if stage is None or workers <= 0:
            return False
        stage.workers = workers
        return True

    def slowest_stages(self, timestamp: int, n: int) -> str:
        """Return up to n longest stages as "build(12), test(10)", longest first, then name."""
        ranked = sorted(
            (-stage.work.duration(stage.workers), name) for name, stage in self.stages.items()
        )
        return ", ".join(f"{name}({-negated})" for negated, name in ranked[:n])

    # -- Level 3 ------------------------------------------------------------------------
    def add_mixed_stage(self, timestamp: int, name: str, durations: list[int]) -> bool:
        """Append a stage with one duration per job; return False for invalid input."""
        if name in self.stages or any(duration <= 0 for duration in durations):
            return False
        self._append(name, MixedWork(list(durations)))  # a copy: add_job appends to it
        return True

    def add_job(self, timestamp: int, name: str, duration: int) -> bool:
        """Add a job to a mixed stage; return False if it can't be added."""
        stage = self.stages.get(name)
        if stage is None or not isinstance(stage.work, MixedWork) or duration <= 0:
            return False
        stage.work.durations.append(duration)
        return True

    # -- Level 4 ------------------------------------------------------------------------
    def set_dependencies(self, timestamp: int, name: str, after: list[str]) -> bool:
        """Make a stage wait for the stages in after; return False for a missing one or a loop."""
        if name not in self.stages or any(other not in self.stages for other in after):
            return False
        # A loop would appear if any new prerequisite is `name` or already waits for it.
        if any(self._waits_for(other, name) for other in after):
            return False
        self.stages[name].after = list(after)
        return True

    def critical_path(self, timestamp: int) -> str:
        """Return the chain that sets the total time, as "build -> test -> deploy"."""
        times = self._schedule()
        path: list[str] = []
        candidates = list(self.stages)
        while candidates:
            # The latest to finish; the name that sorts first breaks ties.
            latest = min(candidates, key=lambda name: (-times[name][1], name))
            path.append(latest)
            candidates = self.stages[latest].after
        # Walking from the final stage toward prerequisites builds the path backward.
        return " -> ".join(reversed(path))
