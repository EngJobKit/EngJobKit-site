## Understand the problem

We rank the points by distance from the origin and return the first `k`. Two simplifications come
before any algorithm:

- **Compare squared distances.** `sqrt` is increasing, so `x² + y²` puts the points in the same
  order as the true distance. It stays an exact integer (at most 2 × 10^8 here, which fits in a
  32-bit int), so there is no floating-point rounding to worry about.
- **The order of the answer doesn't matter,** so we never need the `k` points sorted among
  themselves, only separated from the rest.

| `points` | `k` | Answer | Why |
|---|---|---|---|
| `[[1, 3], [-2, 2], [4, -1]]` | 1 | `[[-2, 2]]` | squared distances 10, 8, 17 |
| `[[2, 2], [2, 2], [9, 9]]` | 2 | `[[2, 2], [2, 2]]` | a repeated point counts twice |
| `[[-5, 0], [0, 5], [6, 1]]` | 2 | `[[-5, 0], [0, 5]]` | a tie inside the answer is fine |
| `[[0, 0], [1, 0]]` | 2 | both points | `k` equal to n returns everything |

The problem promises no tie *at the cut*: the `k`-th closest point is strictly closer than the
`k+1`-th. Without that promise, ask the interviewer which of the tied points to return.

## Brute force

Sort by squared distance and slice:

```python
def k_closest(points, k):
    return sorted(points, key=lambda p: p[0] * p[0] + p[1] * p[1])[:k]
```

**O(n log n)** time and O(n) space. It is correct, short, and on these tests it is as fast as
anything else, because Python's sort runs in C. Say it first. The interviewer will then ask for
better, usually phrased as "what if `k` is much smaller than n?" or "what if the points arrive as a
stream and you can't store them all?"

A slower answer to avoid: keep the `k` closest in a plain list and, whenever a new point beats the
farthest of them, swap it in and scan the list again for the new farthest. That is O(n·k), about 25
million distance computations for 10,000 points and `k = 5,000`, and the large tests reject it.

## The key insight: a max-heap of the k closest so far

Walk through the points once, keeping the `k` closest seen so far. When a new point arrives, the
only point it could replace is the **farthest** of those `k`. So we need fast access to the
farthest kept point, and that is a [max-heap](#/algo/learn/data-structures/heaps) of size `k`,
keyed on distance. Its root is the bar a newcomer must clear:

- While the heap holds fewer than `k` points, push.
- Otherwise, if the new point is closer than the root, replace the root with it. If not, ignore it.

Here is Example 2 with one more point, `[4, 4]`, and `k = 2`. The tree shows the squared distances;
the farthest kept point is at the root:

```tree
values: 18
caption: [3, 3] at 18: fewer than k points, push
---
values: 26 18
highlight: 26
caption: [5, -1] at 26: push. The heap is full; the bar is 26
---
values: 20 18
highlight: 20
caption: [-2, 4] at 20 beats 26: replace the root
---
values: 18 1
highlight: 18
caption: [0, 1] at 1 beats 20: replace the root. The bar drops to 18
---
values: 18 1
highlight: 18
caption: [4, 4] at 32 doesn't beat 18: ignore it. Answer: [3, 3], [0, 1]
```

This is the "top k" pattern with the polarity flipped: to keep the `k` *smallest* distances, use a
heap that evicts the *largest*. See
[heaps and top-k](#/algo/learn/patterns/heaps-and-top-k).

## The solution

```solution
```

Why it works: after each point, the heap holds the `k` closest points seen so far (or all of them,
while fewer than `k` have been seen). A new point closer than the root belongs in that set and the
root no longer does; a point no closer than the root can't be among the `k` closest, because `k`
points already beat or tie it. After the last point, the heap holds the answer.

Details that matter:

- **`heapq` is a min-heap,** so the distance goes in negated: `heap[0]` is the farthest kept point.
- **The tuple `(-d, x, y)`** is compared field by field. Points at equal distance compare on `x`
  and `y`, which are plain integers, so `heapq` never fails on a tie.
- **`heapreplace`** pops the root and pushes the new entry in one O(log k) sift, cheaper than a
  separate `heappop` and `heappush`.
- **Strictly closer (`<`).** With `<=`, a point tied with the root would replace it; with the
  unique-answer promise both give the same result, but `<` does less work.

## Another way: quickselect

We only need the `k` closest separated from the rest, not sorted, and quicksort's partition step
does exactly that. Pick a pivot distance, split the points into closer, equal and farther, and
continue only on the side that contains position `k`:

```python
import random


def k_closest(points, k):
    def dist(p):
        return p[0] * p[0] + p[1] * p[1]

    answer = []
    while k:
        pivot = dist(random.choice(points))
        closer = [p for p in points if dist(p) < pivot]
        same = [p for p in points if dist(p) == pivot]
        if k < len(closer):
            points = closer  # the answer lies among the closer points
        elif k <= len(closer) + len(same):
            return answer + closer + same[: k - len(closer)]
        else:
            answer += closer + same  # all of these are in the answer
            k -= len(closer) + len(same)
            points = [p for p in points if dist(p) > pivot]
    return answer
```

A random pivot splits the points well on average, so the work is n + n/2 + n/4 + ... = **O(n)
on average**, and O(n²) in the unlucky worst case. The "equal" group keeps it fast when many
points share a distance. [Kth Largest Element in an Array](#/algo/problem/a198_kth_largest_element_in_an_array)
walks through quickselect in detail, with an in-place partition that needs no extra lists.

## Complexity

| Approach | Time | Extra space | Best when |
|---|---|---|---|
| Sort and slice | O(n log n) | O(n) | simplest; fine for one batch of points |
| Max-heap of size k | O(n log k) | O(k) | `k` much smaller than n, or a stream |
| Quickselect | O(n) average, O(n²) worst | O(n) here, O(1) in place | one batch, fastest on average |

For the heap solution: each of the n points costs at most one O(log k) heap operation, so
**O(n log k)** time, and the heap holds **O(k)** entries.

## Pitfalls and variations

- **A min-heap of all n points, then `k` pops,** is also correct: O(n) to heapify plus
  O(k log n). It is a fine answer, but it stores every point, so it can't handle a stream.
- **A min-heap of size k** keeps the wrong end: it evicts the *closest* point.
- **`math.sqrt` or `math.dist`** works but is slower and brings floating-point rounding into a
  problem that needs none.
- **Overflow in Java or C++.** Here `x² + y²` is at most 2 × 10^8, which fits in an `int`. With
  coordinates up to 10^5 it wouldn't: compute in `long`.
- **Closest to another point `(a, b)`:** use `(x - a)² + (y - b)²`. Closest to each other is a
  different problem (closest pair, divide and conquer).
- **A stream of points with a query "the k closest so far" at any time:** the size-k max-heap,
  unchanged.
- **Ties at the cut allowed:** decide the rule first (for example, smaller `x` wins), then put it
  in the heap key. With entries `(-d, -x, -y)` the root is the point to evict, and a newcomer
  replaces it when the newcomer's entry is larger.
- **K Closest Elements in a sorted array** (closest to a value `x`) uses binary search and two
  pointers instead, because the input is already sorted.
