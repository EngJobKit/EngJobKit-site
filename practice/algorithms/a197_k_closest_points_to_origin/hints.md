**Hint 1.** You never need the actual distance. `sqrt` is increasing, so comparing `x² + y²`
orders the points the same way, with exact integers and no square roots.

**Hint 2.** Sorting all the points by `x² + y²` and taking the first `k` is a correct
O(n log n) answer. What if `k` is much smaller than n, or the points arrive one at a time?

**Hint 3.** Keep only the `k` closest points seen so far. When a new point arrives, the only one
it can push out is the *farthest* of those `k`. Which heap keeps the farthest on top?

**Hint 4.** A max-heap of size `k` keyed on distance (in Python, push `(-(x*x + y*y), x, y)`
onto `heapq`). If the new point is closer than the top, replace the top. That's O(n log k).
Quickselect, the partition step of quicksort, does it in O(n) on average.
