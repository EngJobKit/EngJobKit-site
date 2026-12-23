**Hint 1.** Checking every interval for every query is O(n · q), up to 10^10 steps here. The
queries can be answered in any order, as long as each answer goes back to its query's position.
Which order makes the work for one query help the next?

**Hint 2.** Answer the queries from smallest to largest, and sweep through the intervals sorted by
left end. Every interval that starts at or before the current query has started for all later
queries too, so each interval needs to be added only once.

**Hint 3.** Among the intervals that have started, you want the smallest one that hasn't ended
yet. Keep them in a [min-heap](#/algo/learn/data-structures/heaps) ordered by size, as
`(size, right)` pairs.

**Hint 4.** Before reading the top of the heap, pop entries while their `right` is smaller than the
query. An interval that ended before this query has also ended before every later one, so
dropping it is safe. Then the top's size is the answer, or `-1` if the heap is empty.
