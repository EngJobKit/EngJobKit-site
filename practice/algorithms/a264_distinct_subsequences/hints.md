**Hint 1.** Walk through `s` with one pointer and through `t` with another. For each letter of
`s` you either skip it, or, if it equals the next letter `t` needs, use it. Both choices can lead
to valid answers, so the count is the sum of the two.

**Hint 2.** With `i` letters of `s` and `j` letters of `t` behind you,
`count(i, j) = count(i + 1, j) + (count(i + 1, j + 1) if s[i] == t[j] else 0)`. When `t` is used
up, that's one way (`count(i, len(t)) = 1`); when `s` runs out first, it's 0.

**Hint 3.** The plain recursion adds the answer up one way at a time, and the answer can be two
billion. But only the pair `(i, j)` matters, so memoize on it: `(len(s) + 1) × (len(t) + 1)`
states, O(1) work each.

**Hint 4.** Bottom-up with one array: `ways[j]` = the ways to spell `t[:j]` with the letters of
`s` seen so far, starting from `ways = [1, 0, 0, ...]`. For each letter of `s`, go through `j`
from `len(t)` **down** to 1 and add `ways[j - 1]` to `ways[j]` where `t[j - 1]` is that letter.
Going down means each letter of `s` is used at most once per way.
