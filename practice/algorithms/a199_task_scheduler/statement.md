A processor has a list of `tasks` to run, each labelled with an uppercase letter. Every task takes
exactly one unit of time. In each unit the processor either runs one task or sits idle, and it may
run the tasks in any order.

There is a cooldown: two tasks with the same label must be at least `n` units apart. If a task with
label `X` runs at time `t`, the next `X` can run at time `t + n + 1` at the earliest. Tasks with
other labels, or idle time, fill the gap.

Return the smallest number of time units needed to run every task.

**Example 1**

```
Input:  tasks = ["X", "X", "X", "Y", "Y", "Z"], n = 2
Output: 7
```

One best order is `X Y Z X Y idle X`. The three `X`s need two units between them, and there are
only three other tasks to put in the four gaps, so one unit must be idle.

```array
label: time
values: X Y Z X Y idle X
highlight: 5
caption: Example 1: each X is at least n = 2 units after the previous one
```

**Example 2**

```
Input:  tasks = ["A", "B", "A", "B", "C", "C"], n = 1
Output: 6
```

`A B C A B C` runs every task with no idle time: each label's two tasks are 3 units apart.

**Example 3**

```
Input:  tasks = ["Q", "Q", "Q", "Q"], n = 3
Output: 13
```

With only one label, every gap is idle: `Q idle idle idle Q idle idle idle Q idle idle idle Q`.

**Constraints**

- `1 <= len(tasks) <= 10^4`
- Each `tasks[i]` is one uppercase English letter.
- `0 <= n <= 10^4`
