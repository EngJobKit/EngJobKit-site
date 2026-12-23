**Hint 1.** With `w` the word length and `k` the number of words, a match has length `k * w`, and
it splits into `k` pieces of length `w` at fixed places. A start is a match exactly when those
pieces, counted, equal the counts of `words`. Checking every start that way is O(n·k·w).

**Hint 2.** Two starts that differ by `w` share all but one piece. Group the starts by their
remainder mod `w`: for one remainder `r`, the cuts at `r, r + w, r + 2w, ...` turn `s` into a
sequence of words, and every candidate start with that remainder is a run of `k` consecutive
words in it.

**Hint 3.** Each of the `w` sequences is now Find All Anagrams with words in place of letters: a
[sliding window](#/algo/learn/patterns/sliding-window) over whole words, with a hash map of word
counts. Add a word on the right; remove words on the left.

**Hint 4.** When the new word isn't in `words` at all, no match can include it: empty the window
and restart after it. When the new word now has more copies than `words` allows, drop words from
the left until it fits. When the window holds `k` words, record its start, then drop its first
word and carry on.
