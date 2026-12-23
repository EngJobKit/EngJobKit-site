**Hint 1.** A running sum can be updated as the window slides, but a running maximum can't: when
the maximum leaves the window, what is the new one? A heap of the window's elements answers that
in O(log n) per step, if you skip entries that have already left. Can you do better?

**Hint 2.** Suppose `nums[i] <= nums[j]` with `i < j`. While both are in the window, `nums[j]` is
at least as large, and `nums[j]` stays in the window longer. So `nums[i]` can never be the maximum
of any window again: throw it away.

**Hint 3.** After throwing away every such element, the candidates left, from oldest to newest,
have strictly decreasing values, and the oldest is the window's maximum. Keep their indices in a
double-ended queue (a deque).

**Hint 4.** For each new index `i`: pop from the back while the value there is `<= nums[i]`, then
push `i`. Pop from the front if that index has slid out of the window (`< i - k + 1`). Once
`i >= k - 1`, the front of the deque holds the maximum. Each index is pushed once and popped at
most once, so the whole pass is O(n).
