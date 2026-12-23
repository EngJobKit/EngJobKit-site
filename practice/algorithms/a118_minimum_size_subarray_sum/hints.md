**Hint 1.** Brute force: from each start, add elements until the sum reaches `target`, and keep
the shortest. That's O(n²). Every number is positive: what does that tell you about the sum when
a subarray grows, or when it shrinks?

**Hint 2.** Growing a subarray only raises its sum, and shrinking it only lowers it. So if
`nums[left..right]` is the shortest subarray reaching `target` that ends at `right`, the one
ending at `right + 1` never starts before `left`. Both ends only move forwards: a
[sliding window](#/algo/learn/patterns/sliding-window).

**Hint 3.** Move `right` forwards, adding `nums[right]` to a running sum. While the sum is at least
`target`, record the window's length, then subtract `nums[left]` and move `left` forwards. Shrink
with a `while`, not an `if`: one new element can let the window drop several old ones.

**Hint 4.** For the O(n log n) follow-up: prefix sums of positive numbers strictly increase, so
for each end you can binary search for the latest start whose prefix sum is at most
`prefix[end + 1] - target`.
