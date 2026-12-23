**Hint 1.** Counting the vowels of every substring of length `k` separately costs O(k) each,
O(n·k) in all. Two neighboring substrings share `k - 1` letters: what changes between them?

**Hint 2.** Moving the window one step brings in one letter on the right and drops one on the left.
Keep a running vowel count and adjust it by those two letters only.

**Hint 3.** For each `right`: add 1 if `s[right]` is a vowel; once `right >= k`, subtract 1 if
`s[right - k]`, the letter leaving, is a vowel. Record the count once the first window is full.

**Hint 4.** A window can't hold more than `k` vowels, so you can stop early as soon as the count
reaches `k`.
