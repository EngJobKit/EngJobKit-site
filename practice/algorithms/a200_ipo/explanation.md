## Understand the problem

Each project has a requirement (`capital[i]`) and a reward (`profits[i]`). Meeting the requirement
costs nothing, and rewards are never negative, so **capital never goes down**. We pick up to `k`
projects, one at a time, and want the largest final capital.

Two consequences shape everything:

- A project you can afford now stays affordable for the rest of the game.
- Doing more projects never hurts (a profit of 0 changes nothing), so the only reason to stop
  before `k` is that nothing affordable is left.

| `k` | `w` | `profits` | `capital` | Answer | Why |
|---|---|---|---|---|---|
| 1 | 5 | `[1, 9]` | `[0, 5]` | 14 | requirement 5 with capital 5 is met: take the 9 |
| 2 | 0 | `[1, 2, 3]` | `[0, 0, 0]` | 5 | everything is affordable: take the two largest |
| 2 | 0 | `[5, 1]` | `[1, 0]` | 6 | the 1 unlocks the 5 |
| 3 | 0 | `[1, 2, 3]` | `[1, 1, 2]` | 0 | nothing is affordable, ever |
| 5 | 2 | `[4, 1]` | `[2, 0]` | 7 | fewer projects than `k` |

## Brute force

Try every sequence: at each step, branch on every affordable project not yet done. That is up to
n × (n - 1) × ... choices, exponential. Memoizing on the set of projects done (the capital is
determined by that set) still leaves 2^n states.

The greedy rule below makes the search unnecessary, and the obvious way to apply it is a scan: for
each of the `k` steps, look through all n projects for the most profitable affordable one not done
yet.

```python
def find_maximized_capital(k, w, profits, capital):
    done = [False] * len(profits)
    for _ in range(k):
        best = max(
            (i for i in range(len(profits)) if not done[i] and capital[i] <= w),
            key=lambda i: profits[i],
            default=-1,
        )
        if best < 0:
            break
        done[best] = True
        w += profits[best]
    return w
```

**O(n·k)**: with 10^5 projects and `k = 10^5` that is 10^10 steps. The large tests reject it.

## The key insight, part 1: take the most profitable affordable project

Suppose an optimal plan's next project is `a`, while some affordable project `b` has a larger
profit. Swap them: do `b` now and `a` in `b`'s old place, or drop `a` if `b` wasn't in the plan.

- `b` is affordable now, by assumption.
- After `b` the capital is at least as high as it would have been after `a`, and capital only
  grows, so every later project in the plan is still affordable (including `a`, which was
  affordable even earlier).
- The final capital doesn't go down.

So some optimal plan always takes the largest affordable profit next. That's the
[exchange argument](#/algo/learn/patterns/greedy) behind the greedy, and it needs both facts from
above: no capital is spent, and profits aren't negative.

Picking the *cheapest* project instead fails the first row of the table: it takes the 1 and never
gets the 9 with `k = 1`.

## The key insight, part 2: two structures, one per question

Each step asks two questions, and each gets its own structure:

- **Which projects just became affordable?** Sort the projects by capital requirement once. The
  affordable ones are always a prefix of that order, and the prefix only grows, so a single
  pointer moving forward finds the newly affordable projects. Over the whole run the pointer moves
  n times in total.
- **Which affordable project pays the most?** Push each newly affordable profit onto a
  [max-heap](#/algo/learn/data-structures/heaps) and pop the top.

Here is `k = 4`, `w = 0`, with the projects already sorted by capital. Each cell is
`capital:profit`; highlighted cells have been pushed onto the heap, dimmed ones are done:

```array
label: projects
values: 0:1 0:2 2:4 3:1 7:9
pointers: next=2
highlight: 0 1
caption: capital 0: push the profits 1 and 2. Pop 2: capital 2
---
label: projects
values: 0:1 0:2 2:4 3:1 7:9
pointers: next=3
highlight: 0 2
dim: 1
caption: capital 2 unlocks 2:4. The heap holds 4 and 1. Pop 4: capital 6
---
label: projects
values: 0:1 0:2 2:4 3:1 7:9
pointers: next=4
highlight: 0 3
dim: 1 2
caption: 3:1 unlocks; 7:9 is still out of reach. Pop a 1: capital 7
---
label: projects
values: 0:1 0:2 2:4 3:1 7:9
pointers: next=5
highlight: 3 4
dim: 0 1 2
caption: capital 7 unlocks 7:9. Pop 9: capital 16 after k = 4 projects
```

The heap after each round of pushes:

```tree
values: 2 1
caption: round 1: pop 2
---
values: 4 1
caption: round 2: pop 4
---
values: 1 1
caption: round 3: pop either 1
---
values: 9 1
caption: round 4: pop 9
```

With `k = 3` the answer would be 7: the 9 is only reachable after three other projects.

```mermaid
flowchart TD
  S["sort projects by capital<br/>pointer at the cheapest"] --> A{"steps left?"}
  A -->|yes| B["push the profit of every project<br/>with capital at most w"]
  B --> C{"heap empty?"}
  C -->|no| D["w += pop the largest profit"]:::accent
  D --> A
  C -->|yes| E["return w: nothing will<br/>ever become affordable"]:::warn
  A -->|no| F["return w"]:::good
```

## The solution

```solution
```

Why it works: by part 1, taking the largest affordable profit at every step is optimal. The heap
always holds exactly the affordable projects not yet done: each project is pushed once, when the
capital first reaches its requirement (the pointer never moves back), and popped at most once. So
each pop is the greedy's choice.

Things to watch:

- **`<=`, not `<`.** A project whose requirement equals the current capital is affordable.
- **Stop when the heap is empty.** Capital can only grow by doing a project, so if nothing is
  affordable now, nothing will be later. Without the check, `heappop` raises on an empty heap.
- **Push inside the loop, before each pop.** Every completed project may unlock more, so refill
  the heap at the start of every step, not just once at the beginning.
- **`k` larger than n** needs nothing special: the heap runs dry and the loop stops.
- **Sort pairs, not two lists separately.** `sorted(zip(capital, profits, strict=True))` keeps each profit
  with its own requirement.

## Complexity

- **Time: O(n log n + k log n).** Sorting is O(n log n). Over the whole run each project is pushed
  once (O(log n) each) and there are at most `k` pops (O(log n) each). Strictly, the pops are at
  most `min(k, n)`.
- **Space: O(n)** for the sorted pairs and the heap.

Compare O(n·k) for the scan: with n = k = 10^5, that's 10^10 against roughly 3 × 10^6.

## Pitfalls and variations

- **Sorting by profit and scanning for the first affordable one** looks clever, but when the most
  profitable projects are expensive, every step rescans them: still O(n·k).
- **One heap with everything, keyed on profit**, and popping until something affordable appears:
  the unaffordable ones you popped must be pushed back, and the cost goes quadratic.
- **A min-heap by mistake** takes the smallest profit each time.
- **If starting a project spent its capital,** the exchange argument breaks (a big profit could
  cost too much to leave room for others), and the problem becomes a knapsack-like search. Say
  this out loud if the interviewer changes the rules.
- **The same two-structure shape** (sort by one key, sweep a pointer, keep a heap on the other key)
  solves [Maximum Subsequence Score](#/algo/problem/a202_maximum_subsequence_score), Maximum
  Performance of a Team, Minimum Cost to Hire K Workers, and meeting-room and CPU scheduling
  problems where jobs arrive by start time and the heap picks among the waiting ones.
- **Course Schedule III** also sorts by one key and keeps a heap on another, but undoes earlier
  choices: see [Course Schedule III](#/algo/problem/a13_course_schedule_iii) and
  [regret greedy](#/algo/learn/patterns/heaps-and-top-k).
