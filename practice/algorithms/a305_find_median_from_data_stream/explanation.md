## Understand the problem

Numbers arrive one at a time, and at any moment the class must report the middle of everything so
far. Here is Example 1 with one more number:

| After | The numbers so far, sorted | Median |
|---|---|---|
| `addNum(7)` | `[7]` | `7.0` |
| `addNum(3)` | `[3, 7]` | `(3 + 7) / 2 = 5.0` |
| `addNum(10)` | `[3, 7, 10]` | `7.0` |
| `addNum(12)` | `[3, 7, 10, 12]` | `(7 + 10) / 2 = 8.5` |
| `addNum(5)` | `[3, 5, 7, 10, 12]` | `7.0` |

Things to notice:

- **Odd and even counts** are computed differently. Since the numbers are integers, a median is
  always a whole number or a half, so it is exact as a float.
- **Duplicates count**: `[-5, -5, -2]` has median `-5`.
- **Negative halves.** The median of `-5` and `-2` is `-3.5`. Integer division gets it wrong in
  every language: Python's `(-5 + -2) // 2` is `-4`, and Java's `(-5 + -2) / 2` is `-3`.
- **Any mix of calls.** Many medians in a row, or many adds in a row that all land on one side of
  the median, must both stay fast.

## Brute force: a list

The direct design keeps the numbers in a list and sorts it when the median is asked for:

```python
def findMedian(self) -> float:
    nums = sorted(self.nums)
    n = len(nums)
    return float(nums[n // 2]) if n % 2 else (nums[n // 2 - 1] + nums[n // 2]) / 2
```

`addNum` is O(1) and `findMedian` is **O(n log n)**. With calls alternating, `n` adds and `n`
medians cost O(n² log n).

The usual improvement keeps the list sorted all the time with `bisect.insort`. Then `findMedian`
just reads the middle, O(1), but every `addNum` is **O(n)**: binary search finds the place in
O(log n), and then every number after it shifts one step to the right.

**Why the tests don't time these out.** In Python, `insort`'s shift is a single block copy in C,
and sorting a list that is sorted except for its last few numbers takes one linear pass. On the
largest input that fits in a test, about 4,000 calls, `insort` runs as fast as the two heaps
below and re-sorting is only a few times slower, so no time limit can separate them. The
interviewer still expects O(log n): with 100 million numbers, each `insort` moves about 400 MB of
memory.

## The key insight: only the middle matters

To report the median you never need the order of the numbers far from the middle. Cut the sorted
numbers into a lower half and an upper half, and the median depends on just two numbers: the
largest of the lower half and the smallest of the upper half.

```array
label: sorted
values: 3 7 10 12
highlight: 0 1
pointers: low=1 high=2
caption: lower half 3 7, upper half 10 12: median (7 + 10) / 2 = 8.5
---
label: sorted
values: 3 5 7 10 12
highlight: 0 1 2
pointers: low=2 high=3
caption: the lower half keeps the extra number: median 7, the top of the lower half
```

That is exactly what a pair of [heaps](#/algo/learn/data-structures/heaps) gives. Keep the lower
half in a **max-heap** called `low`, whose top is its largest number, and the upper half in a
**min-heap** called `high`, whose top is its smallest. Two rules hold between calls:

- **Order:** every number in `low` is at most every number in `high`.
- **Size:** `low` holds as many numbers as `high`, or one more.

Then the median is `low`'s top when the count is odd, and the average of the two tops when it is
even. Both are O(1) to read. Here are the two heaps after the five adds above, as the arrays a
binary heap stores, with each top at index 0:

```array
label: low
values: 7 3 5
highlight: 0
---
label: high
values: 10 12
highlight: 0
caption: five numbers, so the median is low's top: 7
```

**Adding a number** must keep both rules, in O(log n). The simplest way to do that without any
special cases is to send every new number through `low` and on to `high`, then fix the sizes:

```mermaid
flowchart LR
  N(["num"]) --> A["push num<br/>into low"]
  A --> B["move low's top<br/>to high"]
  B --> C{"high bigger<br/>than low?"}
  C -->|yes| D["move high's top<br/>back to low"]:::accent
  C -->|no| E(["done"]):::good
  D --> E
```

Here are the five adds, with each heap written as the set of numbers it holds:

| Call | Push into `low` | Move `low`'s top to `high` | Fix the sizes | Median |
|---|---|---|---|---|
| `addNum(7)` | low {7} | low {}, high {7} | low {7}, high {} | 7.0 |
| `addNum(3)` | low {3, 7}, high {} | low {3}, high {7} | sizes equal: no move | 5.0 |
| `addNum(10)` | low {3, 10}, high {7} | low {3}, high {7, 10} | low {3, 7}, high {10} | 7.0 |
| `addNum(12)` | low {3, 7, 12}, high {10} | low {3, 7}, high {10, 12} | sizes equal: no move | 8.5 |
| `addNum(5)` | low {3, 5, 7}, high {10, 12} | low {3, 5}, high {7, 10, 12} | low {3, 5, 7}, high {10, 12} | 7.0 |

Look at `addNum(10)`: 10 belongs in the upper half, and it gets there in the second step, without
the code ever comparing it to anything. Then 7, the smallest of the upper half, moves back down
because `low` must keep the extra number.

**Why the order rule survives.** The number that moves to `high` is the largest of `low` plus
`num`. If `num` is small, that is `low`'s old top, which was already at most everything in `high`.
If `num` is large, it is `num` itself, and everything left in `low` was at most `high`'s smallest
number, so at most `num` too. Either way `low` stays below `high`. Moving `high`'s smallest number
back down keeps the rule as well, since it is at least everything in `low`.

**Why the size rule survives.** Each add leaves `low` the same size and makes `high` one larger.
If the halves were equal, `high` is now one bigger, and the move back makes `low` the one with the
extra number. If `low` had the extra number, the halves are now equal.

## The solution

```solution
```

What to watch for:

- **Negating for `heapq`.** `low` stores `-num`, so every read of it negates again: `-self.low[0]`
  is its largest number. Mixing up a negated and a plain value is the most common bug here.
- **Return a float.** `float(...)` for the odd case and `/ 2` (true division) for the even one.
  In Java and C++, divide by `2.0`.
- **Which heap gets the extra number** is a choice, but it must be the same choice in `addNum` and
  in `findMedian`.
- **A cheaper add.** Comparing `num` with `low`'s top first lets most adds touch one heap, with at
  most one move to fix the sizes. It does fewer heap operations but needs a case for an empty
  `low`; the complexity is the same.
- **Overflow.** Here the numbers are small. With values near the limits of a 32-bit integer,
  compute the average as `a + (b - a) / 2.0` or in 64 bits.

## Complexity

| Method | Time | Why |
|---|---|---|
| `MedianFinder()` | O(1) | two empty heaps |
| `addNum(num)` | O(log n) | at most three heap pushes or pops |
| `findMedian()` | O(1) | reads the one or two tops |

Space is **O(n)** for the numbers. Compared with the list designs:

| Design | `addNum` | `findMedian` |
|---|---|---|
| list, sorted on each `findMedian` | O(1) | O(n log n) |
| list kept sorted with `insort` | O(n) | O(1) |
| two heaps | O(log n) | O(1) |

## Pitfalls and variations

- **Letting the sizes drift** by more than one, or letting `high` hold the extra number while
  `findMedian` reads `low`'s top.
- **Reading `self.low[0]` on an empty heap.** Designs that compare `num` with a top must handle
  the very first number separately; the push-through above never reads an empty heap.
- **Follow-up: every number is between 0 and 100.** Keep 101 counters. `addNum` is O(1), and the
  median is found by walking the counts until half the numbers have been passed: O(101).
- **Follow-up: 99% of the numbers are between 0 and 100.** Keep the 101 counters plus a count of
  the numbers below 0 and above 100. The median is almost always inside the counters; only when it
  falls among the outliers do you need them, so keep those in a sorted structure or two heaps.
- **Follow-up: the median of the last `k` numbers only** (a sliding window). Numbers must also
  leave. Keep the two heaps and delete lazily: record the numbers that have left, and discard them
  when they reach a top. Every step stays O(log k).
- **Follow-up: another percentile.** For the 90th percentile, keep `low` at nine tenths of the
  numbers instead of half. The tops still give the answer.
- **Follow-up: a stream too large for one machine.** An exact median needs every number. Real
  monitoring systems use approximate quantile sketches, such as t-digest, which keep a small
  summary and answer within a known error.

[Heaps and top-k](#/algo/learn/patterns/heaps-and-top-k) covers heaps that keep only the part
of the data an answer needs, and [running state](#/algo/learn/patterns/running-state-in-one-pass)
the idea of keeping just enough to answer as each value arrives.
