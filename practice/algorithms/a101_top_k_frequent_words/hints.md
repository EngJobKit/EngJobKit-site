**Hint 1.** Two jobs: count how often each word appears (a hash map, one pass), then put the
distinct words in the answer's order and take the first `k`. Beware of `words.count(w)` for each
word: it rescans the whole list every time, which is O(n²).

**Hint 2.** The answer's order is "higher count first, then alphabetical". A single sort key
expresses both: `(-count, word)`. Sorting the distinct words by it is O(m log m) and already a
correct answer.

**Hint 3.** You only need the first `k` words in that order, not all m. A min-heap of
`(-count, word)` tuples has the answer's first word at its root: build it with `heapify` in O(m)
and pop `k` times.

**Hint 4.** If you keep a heap of only `k` words instead (pop whenever it grows past `k`), its root
must be the **weakest** of them: the lowest count, and among equal counts the word that is
**later** in the alphabet. The tie order flips, so `(count, word)` tuples are wrong there; and the
words come out weakest first, so reverse them at the end.
