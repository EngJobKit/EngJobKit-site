**Hint 1.** Think about the first piece only. It is a prefix of `s` that is a palindrome, and
after it comes the rest of the string, which has to be cut the same way. That's a recursion on
where the next piece starts.

**Hint 2.** Pass `start`, the index where the next piece begins. Try every end from `start` to
the last letter; when `s[start:end + 1]` is a palindrome, append it to the path, recurse from
`end + 1`, and pop it. When `start` reaches `len(s)` the path is a complete answer. A prefix that
isn't a palindrome is never extended, which cuts off whole branches at once.

**Hint 3.** Checking a piece with two pointers costs up to `n` steps, and the same substrings
are checked again and again in different branches. Can you answer "is `s[i..j]` a palindrome?"
for every `i` and `j` once, before the search?

**Hint 4.** `s[i..j]` is a palindrome when `s[i] == s[j]` and the inside, `s[i + 1..j - 1]`, is
one too (or is shorter than two letters). Fill a table `pal[i][j]` with `i` going down from the
end, so that row `i + 1` is ready when row `i` needs it. Then every check in the search is a
lookup.
