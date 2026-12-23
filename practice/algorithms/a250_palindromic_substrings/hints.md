**Hint 1.** The brute force checks all n(n + 1)/2 substrings, each in up to n steps: O(n³).
What work does it repeat? Checking `"xevex"` compares the inner `"eve"` again, although `"eve"`
was already checked as a substring of its own.

**Hint 2.** `s[i..j]` is a palindrome exactly when `s[i] == s[j]` and the inside `s[i+1..j-1]` is
a palindrome (an inside of length 0 or 1 always is). A table `pal[i][j]`, filled from short
substrings to long ones, answers each substring in O(1).

**Hint 3.** Every palindrome has a center: a character (odd lengths) or the gap between two
characters (even lengths), 2n - 1 centers in all. Around one center, the palindromes are nested:
`"v"`, `"eve"`, `"level"`. Once one pair of ends fails to match, no longer substring around that
center can be a palindrome.

**Hint 4.** For each center, move `lo` and `hi` outwards while `s[lo] == s[hi]`, adding one to
the count at every step. That is O(n²) time in the worst case (`"aaaa..."`) and O(1) space.
