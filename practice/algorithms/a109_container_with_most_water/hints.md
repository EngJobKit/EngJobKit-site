**Hint 1.** Trying every pair of walls is O(n²). Start instead from the widest container, the
first wall with the last. Every other container is narrower, so to beat it, it has to be taller.

**Hint 2.** The water level is set by the shorter of the two walls. Suppose the left wall is the
shorter one. Pair it with any wall further in: can that container hold more than this one?

**Hint 3.** It can't: it is narrower, and its water is still no higher than the left wall. So the
shorter wall has already had its best container, and can be dropped.

**Hint 4.** Put `lo` at the start and `hi` at the end. Record `min(height[lo], height[hi]) *
(hi - lo)`, then move the pointer at the **shorter** wall inwards. Stop when they meet. One pass,
O(1) space.
