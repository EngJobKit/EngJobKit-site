## Understand the problem

This is a simulation with fixed rules: there is nothing to optimize, only `k` rounds to play
quickly. Each round looks at a window at each end of the remaining line, `candidates` workers
wide, hires the cheapest worker in the two windows, and removes them. Write `c` for `candidates`
and n for the number of workers.

Three details decide the answer:

- **Ties go to the smaller index.** A tie between the two windows goes to the front window, since
  every worker there stands before every worker in the back window.
- **The windows can overlap.** Once fewer than `2c` workers remain, every remaining worker is
  considered, and each must be counted once.
- **A cheap worker in the middle can wait forever,** like the second 2 in Example 2, if hires keep
  happening at the other end.

| `costs` | `k` | `c` | Answer | Why |
|---|---|---|---|---|
| `[2, 9, 1, 2]` | 2 | 1 | 4 | the tie 2 vs 2 goes to the front; then 9 vs 2 |
| `[3, 1, 2]` | 2 | 4 | 3 | the windows cover everyone: the 2 cheapest |
| `[4, 4, 4]` | 3 | 1 | 12 | `k = n`: everyone is hired |
| `[10^9] * 3` | 3 | 1 | 3 × 10^9 | over 2^31: Java and C++ need `long` |

The first row is worth checking by hand: hiring the back 2 on the tie would leave `[2, 9, 1]`,
where the next round hires the 1, for a total of 3. The tie rule changes the answer.

## Brute force

Simulate with a list. Each round, find the cheapest of `line[:c]` and `line[-c:]` (or of the whole
line when it is short), then remove that worker:

```python
def total_cost(costs, k, candidates):
    line = list(costs)
    total = 0
    for _ in range(k):
        if len(line) <= 2 * candidates:
            i = line.index(min(line))  # index() finds the first: the tie rule
        else:
            window = line[:candidates] + line[-candidates:]
            j = window.index(min(window))
            i = j if j < candidates else len(line) - 2 * candidates + j
        total += line.pop(i)
    return total
```

Each round costs O(c) to scan the windows and O(n) for `pop` from the middle of a list:
**O(k·(c + n))**, about 10^10 at the limits. The large tests reject it.

## The key insight: two heaps and two pointers

Between rounds, almost nothing changes: one worker leaves a window and one new worker joins it from
the middle of the line. So instead of rescanning the windows, keep each one in a
[min-heap](#/algo/learn/data-structures/heaps):

- `front` holds the costs in the front window, `back` the costs in the back window.
- `left` is the next unseen worker from the front, `right` the next unseen worker from the back.
  The workers between them, `left..right`, are in neither heap.
- Before each round, top up each heap to `c` workers from its pointer, **but only while
  `left <= right`**. That one condition handles the overlap: once the pointers cross, every
  remaining worker is already in a heap, and no worker is ever in both.
- Hire the cheaper root. On a tie, hire from `front`.

Example 1, `[7, 3, 9, 8, 2, 6, 5]` with `k = 3`, `c = 2`. Highlighted workers are in a heap; the
pointers mark the next unseen worker from each side:

```array
values: 7 3 9 8 2 6 5
pointers: left=2 right=4
highlight: 0 1 5 6
caption: front {3, 7}, back {5, 6}: 3 < 5, hire 3 from the front
---
values: 7 _ 9 8 2 6 5
pointers: left=3 right=4
highlight: 0 2 5 6
caption: 9 joins the front: front {7, 9}, back {5, 6}. Hire 5 from the back
---
values: 7 _ 9 8 2 6 _
pointers: left=3 right=3
highlight: 0 2 4 5
caption: 2 joins the back: back {2, 6}. Hire 2. Total 3 + 5 + 2 = 10
```

The 8 in the middle was never pushed: only `k + 2c` workers at most are ever touched.

```mermaid
flowchart TD
  A["top up front from left, back from right<br/>until the pointers cross"] --> B{"back empty, or front root<br/>no bigger than back root?"}
  B -->|yes| C["hire from front"]:::accent
  B -->|no| D["hire from back"]:::accent
  C --> E{"k hires made?"}
  D --> E
  E -->|no| A
  E -->|yes| F["return the total"]:::good
```

## The solution

```solution
```

Why it works: the heaps always hold exactly the workers the rules look at. Initially they hold the
first `c` and last `c` workers (or everyone, if the pointers meet first). After a hire, the window
that lost a worker gains the next one from its side of the middle, exactly as the rules' window
slides inward, and when the middle is empty the heaps together hold all remaining workers. The
roots are the cheapest of each window, and comparing them with `<=` applies the tie rule between
windows.

Ties *within* one heap don't need an index: two workers with the same cost in the same window are
interchangeable, because which one is removed changes neither the total nor which worker joins next.

Things to watch:

- **Refill only while `left <= right`.** Refilling past that point pushes a worker into both heaps,
  and they could be hired twice.
- **Take from the back only when it is strictly cheaper.** Written the other way round (back wins
  ties), the first row of the table returns 3 instead of 4.
- **An empty heap.** Near the end one heap can run dry: hire from the other.
- **64 bits.** Up to 10^5 hires of up to 10^9 each: keep the total in a `long`.

## Another way: one heap

Push `(cost, index)` for both windows into a single heap. Popping gives the cheapest, and ties fall
to the smaller index automatically. Whether the popped worker came from the front or the back
tells you which pointer to refill from: it was a front worker if its index is below `left`. Same
complexity; the two-heap version just makes the two windows visible.

## Complexity

- **Time: O((k + c) log c).** At most `2c` pushes to fill the heaps, then each of the `k` rounds
  does one pop and at most one push. Each heap holds at most `c` workers, so each operation is
  O(log c).
- **Space: O(c)** for the two heaps.

## Pitfalls and variations

- **Sorting the costs** and taking the `k` smallest ignores the windows: Example 2 would hire both
  2s.
- **One window of size `2c`** instead of `c` at each end: different workers are visible once hires
  happen unevenly at the two ends.
- **Removing from the middle of a Python list** is O(n) per removal: the reason the brute force is
  slow even when `c` is small.
- **Return which workers were hired** (their indices): store `(cost, index)` in the heaps.
- **Windows of different sizes at the two ends,** or windows on a circular line: the same
  heaps-plus-pointers structure, with different refill rules.
- **The same "heap of the frontier, refill from a pointer" idea** runs [IPO](#/algo/problem/a200_ipo),
  where a pointer over sorted projects feeds the heap, and
  [Find K Pairs with Smallest Sums](#/algo/problem/a201_find_k_pairs_with_smallest_sums).
