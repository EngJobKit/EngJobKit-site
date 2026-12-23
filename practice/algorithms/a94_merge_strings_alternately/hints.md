**Hint 1.** Walk an index `i` from 0 upward. At each step, take `word1[i]` and then `word2[i]`,
as long as each exists.

**Hint 2.** How far must `i` go? Until the *longer* word runs out: `max(len(word1), len(word2))`
steps. Check `i < len(word)` before reading each word, so the shorter one simply stops
contributing.

**Hint 3.** Collect the letters in a list (or a `StringBuilder` in Java) and join once at the end.
Strings are immutable in Python and Java, so `merged += letter` can copy the whole string every
time, which is O(n²) in the worst case.

**Hint 4.** An equivalent shape: alternate through the common length `min(len(word1),
len(word2))`, then append `word1[k:]` and `word2[k:]`, where `k` is that common length. One of the
two tails is empty.
