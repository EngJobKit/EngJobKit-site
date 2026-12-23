**Hint 1.** Start with a list that you sort when asked: O(n log n) per `findMedian`. Keeping the
list sorted as numbers arrive finds each spot in O(log n), but shifting the numbers after it is
O(n). Of all the numbers, which ones do you actually need to report the median?

**Hint 2.** Only the one or two numbers in the middle. Picture the sorted numbers cut into a
lower half and an upper half. The median depends only on the largest number of the lower half and
the smallest number of the upper half.

**Hint 3.** A max-heap hands you the largest number of a set in O(1), and a min-heap the
smallest. Keep the lower half in a max-heap and the upper half in a min-heap, with equal sizes or
one extra number in the lower half. See [heaps](#/algo/learn/data-structures/heaps).

**Hint 4.** To add a number, push it into the lower half, then move the lower half's top to the
upper half, and if the upper half has become bigger, move its top back. Every number in the lower
half stays at most every number in the upper half. Python's `heapq` only makes min-heaps, so
store the lower half negated.
