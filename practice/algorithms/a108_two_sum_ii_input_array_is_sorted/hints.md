**Hint 1.** Trying every pair is O(n²). The hash map from [Two Sum](#/algo/problem/a01_two_sum)
is O(n) time but O(n) space, and it ignores the one thing this input gives you: it's sorted.

**Hint 2.** Sorted means you can find a number's partner `target - x` with binary search. That's
O(n log n) time and O(1) space. Can you avoid searching from scratch for every element?

**Hint 3.** Look at the smallest and the largest number together. If their sum is too small,
what does that say about the smallest number? It is too small even with the biggest partner
there is.

**Hint 4.** Put `lo` at the start and `hi` at the end. If the sum is below `target`, move `lo`
right; if above, move `hi` left; if equal, return `[lo + 1, hi + 1]`. Every move rules out one
element for good, so the walk takes at most n - 1 steps.
