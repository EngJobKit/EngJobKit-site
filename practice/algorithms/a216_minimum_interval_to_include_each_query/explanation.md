## Understand the problem

Each interval covers the integers from `left` to `right`, **both ends included**, so `[10, 20]`
has size 11 and `[5, 5]` has size 1. For every query we want the smallest interval that contains
it. The queries are independent: the answer to one doesn't depend on the others, and the output
just has to put each answer in its query's position.

Example 1, with the intervals drawn and the queries 3, 5, 7 and 11:

```intervals
intervals: [2,5] [3,4] [6,9] [1,10]
caption: 3 sits in three intervals, 5 and 7 in two each, 11 in none
```

| Query | Intervals containing it | Answer |
|---|---|---|
| 3 | `[3, 4]` size 2, `[2, 5]` size 4, `[1, 10]` size 10 | 2 |
| 5 | `[2, 5]` size 4, `[1, 10]` size 10 | 4 |
| 7 | `[6, 9]` size 4, `[1, 10]` size 10 | 4 |
| 11 | none | -1 |

Edge cases to check by hand: a query exactly on an endpoint is inside (`[10, 20]` contains 10 and
20); several intervals can tie for the smallest size, and that's fine, since only the size is
returned; queries may repeat and come in any order; and a query no interval reaches gets `-1`.

## Brute force

Check every interval for every query:

```python
answers = []
for q in queries:
    sizes = [right - left + 1 for left, right in intervals if left <= q <= right]
    answers.append(min(sizes, default=-1))
```

That's **O(n · q)**: with `10^5` of each, `10^10` checks, hours in Python. A natural tweak, sorting
the intervals by size and stopping at the first one that contains the query, is fast when every
query sits in a small interval, but a query that no interval contains still checks them all, so
the worst case is unchanged.

## The key insight: answer the queries in sorted order

We know all the queries up front, so we can answer them in whatever order is most convenient (an
**offline** algorithm). Sort them, and watch what happens to the intervals as the query value
grows:

- An interval **starts counting** once `left <= q`, and from then on it has started for every
  later query too.
- An interval **stops counting** once `right < q`, and it never comes back, since later queries
  are even larger.

So each interval enters once and leaves once, in a single sweep, as in the
[sweep line](#/algo/learn/patterns/counting-overlaps-with-a-sweep-line) for counting overlaps.
Sort the intervals by `left` and keep a pointer: before each query, add every interval whose
`left` has been reached.

Among the intervals that have started, we need the smallest one that hasn't ended. That's a
[min-heap](#/algo/learn/data-structures/heaps) ordered by size, holding `(size, right)` pairs so
we can tell whether the top has ended.

```mermaid
flowchart TD
  Q["next query q,<br/>smallest first"] --> P["push (size, right) for every<br/>interval with left <= q"]
  P --> T{"heap's top has<br/>right < q?"}
  T -->|yes| D["pop it: it's over for good"]:::warn
  D --> T
  T -->|no| A["answer = top's size,<br/>or -1 if the heap is empty"]:::good
  A --> Q
```

### Removing ended intervals only when they reach the top

Intervals end in an order that has nothing to do with their size, so finding and removing every
ended interval from the heap would be slow. We don't need to. An ended interval that is buried
in the heap can't be the answer: the top is no bigger, and we only read the top after making sure
it hasn't ended. When a buried one rises to the top later, it's still ended (queries only grow),
and it's popped then. This is **lazy deletion**, as in the
[heapq mechanics](#/algo/learn/patterns/heapq-mechanics) notes. Each interval is pushed once and
popped at most once.

Example 1, sorted by `left`: `[1, 10]`, `[2, 5]`, `[3, 4]`, `[6, 9]`. The array is the heap as
Python stores it, with `(size, right)` pairs and the smallest at index 0:

```array
label: heap
values: (2,4) (10,10) (4,5)
highlight: 0
caption: q = 3: push [1,10], [2,5], [3,4]. The top ends at 4 >= 3: answer 2
---
label: heap
values: (4,5) (10,10)
highlight: 0
caption: q = 5: nothing new starts. Pop (2,4), which ended at 4; then answer 4
---
label: heap
values: (4,9) (10,10)
highlight: 0
caption: q = 7: push [6,9] as (4,9); pop (4,5), ended. Answer 4
---
label: heap
values: _
caption: q = 11: pop (4,9) and (10,10), both ended. The heap is empty: -1
```

Notice the query 5: the interval `[3, 4]` was the best answer for 3 and is useless for 5, and it
is dropped exactly when it would have given a wrong answer.

## The solution

```solution
```

**Why it's correct.** When query `q` is answered, the heap holds every interval with
`left <= q` (the pointer has pushed them all) and nothing else, minus some that were popped
because they ended before `q` or before an earlier query. After the popping loop, the top
doesn't end before `q`, so it contains `q`. Any interval that contains `q` has `left <= q`, so it
was pushed, and it hasn't been popped, because only ended intervals are. It's somewhere in the
heap, so its size is at least the top's. So the top's size is the smallest size among the
intervals containing `q`.

Details that matter:

- **Keep each query's position.** Sorting `(q, j)` pairs keeps the original index `j` with each
  value, and duplicates are handled for free: equal queries simply get the same answer twice.
- **`right < q` to pop, not `<=`.** An interval whose `right` equals the query still contains it;
  Example 3 depends on this.
- **Size is `right - left + 1`.** Forgetting the `+ 1` makes `[5, 5]` size 0.
- **Ties in the heap** compare `right` next, which is harmless: any of the tied intervals gives
  the same size.

## Complexity

With `n` intervals and `q` queries:

- **Time: O(n log n + q log q).** Sorting both lists, plus at most one push and one pop per
  interval at O(log n) each. The pointer only moves forward, so the scanning is O(n) in total.
- **Space: O(n + q)** for the sorted copies, the heap and the answers.

## Another way: smallest interval first

Flip the loops: sort the intervals by **size**, and let each one answer every query in
`[left, right]` that doesn't have an answer yet. The first interval to reach a query is the
smallest that contains it. The trick is skipping the queries already answered: keep the distinct
query values sorted, and a "next unanswered value" pointer per position, with path compression as
in [union-find](#/algo/learn/data-structures/union-find). Each value is answered once, so the
total is O(n log n + q log q) again, with near-constant time per skip. It's a good second answer
if the interviewer asks for something other than a heap.

## Pitfalls and variations

- **Answering in the given order.** The sweep only works with sorted queries; answering them as
  they come means intervals would have to leave and come back.
- **Popping every ended interval eagerly.** Without a way to find them, that means scanning the
  heap, O(n) per query, and the gain is gone.
- **Ordering the heap by `right`.** That finds the interval that ends first, not the smallest
  one. The heap is ordered by size; `right` is only there to recognise ended intervals.
- **Queries that arrive one at a time** (online): build a segment tree over the compressed
  coordinates in which each interval lowers its range to at most its size; then each query reads
  one point, O(log n).
- **How many intervals contain each query?** No heap needed: with the lefts and rights sorted
  separately, the count is `bisect_right(lefts, q) - bisect_left(rights, q)`.
- Related heap sweeps: [Meeting Rooms II](#/algo/problem/a215_meeting_rooms_ii) keeps the end
  times of the rooms in use, and
  [Merge k Sorted Lists](#/algo/problem/a42_merge_k_sorted_lists) keeps the smallest head of
  each list. See [heaps and top-k](#/algo/learn/patterns/heaps-and-top-k).
