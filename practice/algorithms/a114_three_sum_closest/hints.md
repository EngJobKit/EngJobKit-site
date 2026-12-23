**Hint 1.** Trying every triple is O(n³). This is [3Sum](#/algo/problem/a02_three_sum) with "equal
to 0" replaced by "as close to `target` as possible". What did 3Sum do to get to O(n²)?

**Hint 2.** Sort, fix the first number `nums[i]`, and look for the best pair among the numbers after
it with two pointers, `lo` just after `i` and `hi` at the end.

**Hint 3.** If the total is below the target, moving `hi` left only makes it smaller, so `nums[lo]`
can't do better with any partner left: move `lo` right. If it's above, move `hi` left. Every total
you see is a candidate: keep the one with the smallest `abs(total - target)`.

**Hint 4.** If a total equals the target, return it straight away: nothing is closer. Start `best`
at a real sum, such as the first three numbers, rather than a huge sentinel that can overflow when
you subtract `target` from it.
