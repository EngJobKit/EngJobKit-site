**Hint 1.** Checking every substring is O(n³), and growing each start with a running balance (+1
for `(`, -1 for `)`) is O(n²). For one pass, think about [Valid
Parentheses](#/algo/problem/a27_valid_parentheses): a stack matches each `)` with its `(`. What if
the stack holds **indices** instead of characters?

**Hint 2.** When a `)` matches the `(` on top of the stack, the matched pair, and any matched pairs
between and around them, form a valid substring. Where does it start? Right after the nearest
position to the left that is *not* matched: the new top of the stack.

**Hint 3.** An unmatched `)` can never be inside a valid substring, so it is a wall. Keep the index of
the latest wall at the bottom of the stack, starting with -1 (a wall just before the string). On
`(`, push its index. On `)`, pop; if the stack is now empty, this `)` is the new wall, so push it;
otherwise the valid run ends at `i` and has length `i - stack[-1]`.

**Hint 4.** For O(1) space, count instead. Scan left to right with counts of `(` and `)`: equal counts
mean a valid run of twice that length, and more `)` than `(` means reset both to 0. That misses runs
like the `()` in `"(()"`, where the counts never become equal, so do a second scan from right to
left with the roles swapped.
