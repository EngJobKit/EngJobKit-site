**Hint 1.** The brute force adds up both sides from scratch for every index: O(n) per index,
O(n²) in all. Neighbouring indices share almost all of that work.

**Hint 2.** Moving from index `i` to `i + 1` changes the left sum by one element: `nums[i]` joins
it. So the left sum can be a single running total, updated in O(1) per step.

**Hint 3.** You don't need a second running total for the right side. If you know the sum of the
whole array, then `right = total - left - nums[i]`.

**Hint 4.** Compute `total` in one pass. In a second pass, check `left == total - left - nums[i]`
**before** adding `nums[i]` to `left`, and return the first index that passes.
