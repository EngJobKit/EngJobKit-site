- `set_dependencies(timestamp, name, after) -> bool` makes stage `name` wait for the stages in `after` (a `list[str]`), replacing whatever it waited for before. An empty list means it starts at time 0. Returns `False`, changing nothing, if `name` or a listed stage doesn't exist, or if a stage would then wait for itself, directly or through others.
- `critical_path(timestamp) -> str` returns the chain of stages that sets the total time, as `"build -> test -> deploy"`. It ends with the stage that finishes last. Before each stage comes the one that finishes last among those it waits for, back to a stage that waits for nothing. Ties go to the name that sorts first. Returns `""` with no stages.

Until it is set, a stage waits for the stage added just before it, and the first stage waits for nothing.

Changed behaviour: a stage starts as soon as every stage it waits for has finished. Stages that don't wait for each other can run at the same time, each with its own workers. `total_time` and `jobs_completed` follow this schedule. `slowest_stages` still ranks each stage by how long it takes on its own.
