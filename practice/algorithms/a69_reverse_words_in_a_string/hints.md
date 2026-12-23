**Hint 1.** In Python, `s.split()` with no argument splits on runs of spaces and drops the empty
pieces, so `" ".join(reversed(s.split()))` is a correct O(n) answer. Expect the follow-up: do it
without `split`, in place, with O(1) extra space.

**Hint 2.** What happens if you reverse the whole string, character by character? The words come
out in the right order, but each word is spelled backwards.

**Hint 3.** So reverse twice: first the whole string, then each word on its own. To also squeeze
the spaces, copy each word towards the front with a write index as you go, putting exactly one
space before every word except the first.

**Hint 4.** After reversing everything, keep `read` and `write` indices. Skip spaces with `read`.
At the start of a word, if `write > 0`, write one space. Copy the word's characters from `read` to
`write`, then reverse the part just written. At the end, the answer is the first `write`
characters. `write` never passes `read`, so nothing unread is overwritten.
