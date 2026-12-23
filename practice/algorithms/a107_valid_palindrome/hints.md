**Hint 1.** The direct way works: keep the letters and digits, lower-case them, and compare the
result with its reverse. That is O(n) time but O(n) extra space for the copy. What would you
compare if you couldn't make one?

**Hint 2.** A palindrome check compares the first character with the last, the second with the
second to last, and so on. Put one pointer at each end of `s` and move them towards each other.

**Hint 3.** A pointer standing on a character that doesn't count (a space, a comma) moves on
without comparing anything. Only when both pointers stand on letters or digits do you compare
them, ignoring case.

**Hint 4.** Loop while `lo < hi`: skip a non-alphanumeric character on either side, return `False`
on a mismatch, otherwise move both pointers inwards. Digits count too, so test with
`isalnum()`, not `isalpha()`.
