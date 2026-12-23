**Hint 1.** Every candidate has the same length `k`, so the largest average belongs to the
largest sum. Find the largest sum of `k` consecutive numbers and divide once at the end.

**Hint 2.** Summing every window from scratch costs O(k) per window, O(n·k) in all. Neighboring
windows share `k - 1` numbers.

**Hint 3.** Slide a [fixed-size window](#/algo/learn/patterns/sliding-window): compute the first
window's sum, then for each step add the number that enters and subtract the one that leaves,
`nums[right] - nums[right - k]`.

**Hint 4.** Start the best sum at the first window's sum, not at 0: every sum may be negative. In
Java and C++, divide as floating point (`(double) best / k`), not as integers.
