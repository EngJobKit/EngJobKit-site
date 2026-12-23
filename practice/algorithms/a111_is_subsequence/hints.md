**Hint 1.** Read `t` from left to right. When you meet the first character of `s`, is there any
reason not to use that copy, rather than a later one?

**Hint 2.** There isn't: matching a character as early as possible leaves the most of `t` for the
rest of `s`. So the greedy choice, "take the first match", is always safe.

**Hint 3.** Keep a pointer `i` into `s`. Walk through `t`; whenever `t[j] == s[i]`, move `i`
forward. `s` is a subsequence exactly when `i` reaches `len(s)`. That's O(len(t)) time and O(1)
space, with no table.

**Hint 4.** For the follow-up, preprocess `t` once: for each letter, the sorted list of positions
where it occurs. Then each character of `s` is a
[binary search](#/algo/learn/patterns/binary-search) for its first position after the previous
match.
