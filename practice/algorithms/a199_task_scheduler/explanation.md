## Understand the problem

Every task takes one unit, so the answer is `len(tasks)` plus the number of idle units we are
forced to insert. Idle time appears only when every label with tasks left is still cooling down.
The input order doesn't matter, only how many tasks each label has.

| `tasks` | `n` | Answer | Why |
|---|---|---|---|
| `["M", "N", "M"]` | 0 | 3 | no cooldown: never idle |
| `["K"]` | 5 | 1 | one task, nothing to wait for |
| `["A", "B", "C", "A", "B", "C"]` | 2 | 6 | `A B C A B C`: the other labels fill every gap |
| `["A", "B", "B", "B"]` | 1 | 5 | `B A B idle B` |
| `["Z", "Z"]` | 10,000 | 10,002 | 10,000 idle units between the two |

The last row is why the cooldown's size matters: with `n` up to 10^4 and 10^4 tasks of one label,
the answer is about 10^8 time units, even though there are only 10^4 tasks.

## Brute force

Trying every order of the tasks is factorial: hopeless beyond a handful of tasks.

A natural next step simulates the processor one time unit at a time, running some ready label in
each unit. Two problems:

- **Which label?** Picking in alphabetical order fails `["A", "B", "B", "B"]` with `n = 1`: it runs
  `A B idle B idle B`, 6 units, when `B A B idle B` takes 5. Picking the label with the fewest
  tasks left fails the same way.
- **Idle units cost time too.** The loop runs once per time unit, idle ones included: up to about
  `len(tasks) × (n + 1)` iterations. That's 10^8 for the largest inputs, many seconds in Python,
  and the large tests reject it.

## The key insight: run the label with the most tasks left

When the processor is free, run the ready label with the **most remaining tasks**. That label is
the one that can force idle time at the end: if it falls behind, its last tasks end up with nothing
to separate them. Running it as early as possible spreads it out, and the labels with fewer tasks
fill its gaps. (The counting argument below proves that this greedy is optimal.)

Two structures make each step cheap:

- A [max-heap](#/algo/learn/data-structures/heaps) of the ready labels' remaining counts. The top
  is the label to run.
- A [queue](#/algo/learn/data-structures/stacks-and-queues) of cooling labels, each with the time it
  becomes ready again. Every cooldown has the same length, so labels leave the queue in the order
  they entered it: a plain FIFO queue, not a second heap.

And one trick removes the idle-time cost: when the heap is empty, nothing can run until the first
cooling label is ready, so **jump the clock straight there**.

Example 1, `X X X Y Y Z` with `n = 2` (counts X3, Y2, Z1). A label that runs at time `t` is ready
again at `t + 3`:

| time | ready (heap) | cooling (label: ready at) | runs |
|---|---|---|---|
| 0 | X3 Y2 Z1 | | X |
| 1 | Y2 Z1 | X2: 3 | Y |
| 2 | Z1 | X2: 3, Y1: 4 | Z (its last task) |
| 3 | X2 | Y1: 4 | X |
| 4 | Y1 | X1: 6 | Y (its last task) |
| 5 | empty | X1: 6 | nothing: jump to time 6 |
| 6 | X1 | | X (its last task) |

```array
label: time
values: X Y Z _ _ _ _
highlight: 0 1 2
caption: times 0 to 2: the heap gives X, then Y, then Z
---
label: time
values: X Y Z X Y _ _
highlight: 3 4
caption: X and Y come back from the queue at times 3 and 4
---
label: time
values: X Y Z X Y idle X
highlight: 5
caption: at time 5 the heap is empty: jump to 6, when X is ready. Total 7
```

## The solution

```solution
```

Why the counts are all the heap needs: labels with the same count are interchangeable, so the
heap stores only the counts, negated because `heapq` is a min-heap. The queue entries carry the
count along with the ready time, and a count that reaches 0 is simply dropped.

Details that matter:

- **Ready at `time + n + 1`, not `time + n`.** A task at time 0 with `n = 2` leaves times 1 and 2
  for other work; the label can run again at time 3.
- **Release before choosing.** Labels whose cooldown has ended go back into the heap before the
  heap is consulted, so they compete with the labels already there.
- **The jump.** Without it the loop is O(len(tasks) × n) instead of O(len(tasks)).

## Another way: count the frames

The greedy also has a closed form. Let `m` be the largest count and `p` the number of labels that
have it. Lay out the schedule as rows of `n + 1` slots, one most-frequent task starting each row.
There are `m - 1` full rows, then a last row holding just the `p` most frequent labels:

```grid
collabels: 0 1 2
rowlabels: 1 2 3
X Y Z
X Y idle
X . .
highlight: 1,2
dim: 2,1 2,2
caption: Example 1: m = 3, p = 1. (3 - 1) rows of n + 1 = 3, plus 1: 7 units
```

The `X`s can't be closer than `n + 1` apart, so no schedule is shorter than `(m - 1) * (n + 1) + p`.
The other labels fill the gaps in the rows; if there are more of them than gaps, the rows just get
longer and there is no idle time at all, so the answer is `len(tasks)`. Example 2 has
`(2 - 1) * 2 + 3 = 5` but 6 tasks, so its answer is 6:

```grid
collabels: 0 1 2
rowlabels: 1 2
A B C
A B C
caption: Example 2: rows wider than n + 1 = 2, so no idle time: 6 units
```

```python
from collections import Counter


def least_interval(tasks, n):
    counts = Counter(tasks).values()
    m = max(counts)
    p = sum(1 for c in counts if c == m)
    return max(len(tasks), (m - 1) * (n + 1) + p)
```

Both answers are O(len(tasks)). The formula is shorter; the heap is easier to derive under pressure,
and it extends to the variations below, where the formula doesn't apply. Give whichever you can
justify, and mention the other.

## Complexity

- **Time: O(N log L)** for N tasks and L ≤ 26 distinct labels, which is **O(N)**. Each task is
  popped from the heap once, pushed back at most once and queued at most once, and each heap
  operation is O(log 26). The clock jumps over idle stretches, so idle time costs nothing.
- **Space: O(L)** = O(1): the counts, the heap and the queue each hold at most 26 entries.

## Pitfalls and variations

- **A min-heap by mistake** runs the rarest label first, which is the wrong greedy.
- **Forgetting `max(len(tasks), ...)`** in the formula: with many labels the frame count is too
  small (Example 2 would return 5).
- **Stepping through idle time** one unit per loop: correct, but O(N·n).
- **Return the schedule itself** (or rearrange a string so equal letters are at least `k` apart):
  the same heap and queue, appending each label or `idle` as you go. It may be impossible when
  idle isn't allowed, which happens exactly when the formula exceeds the string's length.
- **Reorganize String** is the case `n = 1` with no idle allowed.
- **Tasks must run in the given order** (Task Scheduler II): no choice left, so no heap. Keep a hash
  map from label to the earliest time it may run next, and walk the list.
- **Several processors** or tasks of different lengths turn this into a real scheduling problem;
  heaps of "time when free" are the usual starting point.

The heap-plus-queue loop is the same "pop the best, push it back later" shape as
[Last Stone Weight](#/algo/problem/a196_last_stone_weight). See
[heaps and top-k](#/algo/learn/patterns/heaps-and-top-k) and the
[greedy pattern](#/algo/learn/patterns/greedy).
