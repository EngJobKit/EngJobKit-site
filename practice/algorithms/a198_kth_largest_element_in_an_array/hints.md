**Hint 1.** Sorting and reading `sorted(nums)[len(nums) - k]` is a correct O(n log n) answer. The
question is how to avoid ordering the values you don't care about.

**Hint 2.** Keep the `k` largest values seen so far in a **min**-heap. Its root is the smallest of
them, the bar a new value must beat. After every value has been seen, the root is the answer:
O(n log k).

**Hint 3.** For O(n) on average, borrow quicksort's partition step: pick a pivot, move smaller
values to its left and larger ones to its right. The pivot then sits at its final sorted index, and
you only need to continue on the side that contains index `len(nums) - k`.

**Hint 4.** Choose the pivot at random, so sorted input can't make every split lopsided, and
partition three ways (less than, equal to, greater than the pivot), so an array full of equal
values finishes in one pass instead of n.
