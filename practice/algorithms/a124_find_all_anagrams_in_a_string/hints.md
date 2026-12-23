**Hint 1.** An anagram of `p` has exactly `len(p)` letters, so only the substrings of that length
matter, and a substring is an anagram exactly when its letter counts equal `p`'s.

**Hint 2.** Counting each substring from scratch is O(len(p)) per start. Moving one position right
changes the window by one letter in and one letter out: slide a
[fixed-size window](#/algo/learn/patterns/sliding-window) and update the counts by those two
letters.

**Hint 3.** Comparing 26 counts at every step is O(26n), already linear. To test in O(1), keep
`diff[c]`, the window's count of `c` minus `p`'s count, and `off`, the number of letters whose
`diff` isn't 0. The window is an anagram exactly when `off == 0`.

**Hint 4.** When a letter's `diff` changes, `off` can only change if the `diff` was 0 before (it
becomes unbalanced: `off += 1`) or is 0 after (it becomes balanced: `off -= 1`). Each step changes
two letters, so it costs O(1).
