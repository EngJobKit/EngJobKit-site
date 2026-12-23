## Understand the problem

A plot can take a new flower when it is empty and both neighbors are empty, with the space beyond
either end counting as empty. New flowers count as neighbors too, so planting one plot rules out
the plots on either side. The question is whether at least `n` flowers fit.

| `flowerbed` | `n` | Answer | Why |
|---|---|---|---|
| `[0, 0, 1, 0, 0, 0, 1]` | 2 | True | plots 0 and 4 |
| `[1, 0, 0, 0, 0, 1]` | 2 | False | four empty plots between flowers hold only one |
| `[0, 0]` | 1 | True | the edges count as empty |
| `[0, 1, 0]` | 1 | False | both empty plots touch the flower |
| `[1, 0, 1]` | 0 | True | planting nothing always works |

Clarify early: may you return as soon as `n` fit? (Yes.) May you change the list? (Better not,
unless the interviewer says so: the caller may still need it.)

## Brute force

Trying every subset of empty plots and keeping the largest valid one is correct, but there are
2^k subsets of k empty plots. A gentler brute force repeats "scan from the start for the first plot
that can take a flower, and plant it" `n` times. Each scan is O(L) for a bed of L plots, so that's
**O(n · L)**: with 20,000 empty plots and `n = 10,000`, about 100 million steps.

## The key insight: plant at the first plot that can take a flower

Both brute forces end up planting in the leftmost free plot first. That choice is always safe.
Say the leftmost plot that can take a flower is `p`, and some best plan puts its first new flower
at `q`, which can't be left of `p`. Moving that flower from `q` to `p` keeps the plan valid:
`p - 1` is empty, and `p + 1` is either `q` itself (now empty) or a plot the plan didn't use, since
`q` was its first flower. So some best plan starts at `p`, and the same argument applies to the
rest of the bed. That's a [greedy](#/algo/learn/patterns/greedy) choice, justified by an exchange
argument.

So one pass from left to right is enough. The only thing to remember from the past is whether the
plot to the left holds a flower, old or new: [running state in one
pass](#/algo/learn/patterns/running-state-in-one-pass). Walking Example 1, with `F` marking a newly
planted flower:

```array
label: flowerbed
values: 0 0 1 0 0 0 1
pointers: i=0
highlight: 0
caption: edge, 0, 0: free on both sides. Plant (1 planted)
---
label: flowerbed
values: F 0 1 0 0 0 1
pointers: i=1
dim: 1
caption: the new flower is on the left: skip
---
label: flowerbed
values: F 0 1 0 0 0 1
pointers: i=3
dim: 3
caption: plot 2 has a flower: skip
---
label: flowerbed
values: F 0 1 0 0 0 1
pointers: i=4
highlight: 4
caption: 0, 0, 0: plant (2 planted). That's n, so return True
```

On `[1, 0, 0, 0, 0, 1]` the walk plants at plot 2, which blocks plot 3, and plot 4 touches the
flower at 5: one flower, so `n = 2` is `False`.

```mermaid
flowchart TD
  P["plot i"] --> E{"plot empty, left empty,<br/>right empty or edge?"}
  E -- yes --> Pl["plant: planted += 1"]:::good
  Pl --> D{"planted >= n?"}
  D -- yes --> T["return True"]:::good
  D -- no --> L1["left is now full"]
  E -- no --> L2["left = this plot"]
  L1 --> P
  L2 --> P
```

## The solution

```solution
```

The `left_full` variable stands in for writing a `1` into the list. Many solutions do write it
(`flowerbed[i] = 1`), which is also correct, but it changes the caller's data. Returning `True` as
soon as `n` flowers fit also handles a large `n` quickly. `n == 0` falls through to `planted >= n`,
which is `True`.

## Complexity

- **Time: O(L)** for L plots, one pass, possibly stopping early.
- **Space: O(1).** Two counters and a flag.

## Pitfalls and variations

- **Forgetting the edges.** Plot 0 has no left neighbor; treat it as empty. Reading
  `flowerbed[i - 1]` at `i = 0` in Python silently reads the *last* plot.
- **Forgetting new flowers.** Checking only the original list plants two flowers side by side in
  `[0, 0, 0]`.
- **`n == 0`.** The answer is `True` even for a full bed; a loop that only returns inside the
  planting branch misses it.
- **Counting runs instead.** Between two flowers, a run of k empty plots takes `(k - 1) // 2` new
  flowers; a run touching one edge takes `k // 2`, and a fully empty bed takes `(k + 1) // 2`.
  Summing the runs gives the same answer, but the three cases are easy to get wrong, which is why
  the plot-by-plot walk is usually safer to write in an interview.
- **A circular bed** (the last plot touches the first): rotate the list so it starts at an existing
  flower, and append a copy of that flower at the end. Now the linear walk sees both real neighbors
  of every plot. A circular bed with no flowers at all takes `L // 2`.
- The same "the leftmost choice is always safe" reasoning drives
  [Non-overlapping Intervals](#/algo/problem/a17_non_overlapping_intervals).
