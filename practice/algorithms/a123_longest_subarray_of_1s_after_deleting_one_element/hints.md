**Hint 1.** Trying every deletion and then measuring the longest run is O(n²). Look at it the other
way round: after deleting one element, what did the final run of 1s look like in the original
array?

**Hint 2.** It was a window of `nums` holding at most one 0, the element that got deleted, so its
length after the deletion is the window's length minus 1. If the window has no 0, one element must
still go somewhere, and the answer is the same: one less than the window.

**Hint 3.** So find the longest window with at most one zero and subtract 1: the
[sliding window](#/algo/learn/patterns/sliding-window) of Max Consecutive Ones III with `k = 1`.

**Hint 4.** With only one zero allowed, you don't need to shrink step by step. Remember the index
of the last zero; when a new zero arrives, move `left` straight to just after the previous one.
