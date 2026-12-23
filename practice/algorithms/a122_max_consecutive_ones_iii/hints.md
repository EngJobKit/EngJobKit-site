**Hint 1.** Changing a 0 only helps if it ends up inside the run. So rephrase the question: what is
the longest subarray that contains at most `k` zeros?

**Hint 2.** Removing elements from a subarray never adds zeros, and adding elements never removes
any. If a subarray has too many zeros, so does every subarray containing it. That's the condition a
[sliding window](#/algo/learn/patterns/sliding-window) needs.

**Hint 3.** Move `right` forwards and count the zeros in the window. While the count is above `k`,
move `left` forwards, lowering the count when a 0 leaves. Then the window is valid: record its
length.

**Hint 4.** Each index enters the window once and leaves at most once, so the inner loop adds up to
O(n) over the whole pass, even though one step can move `left` a long way.
