**Hint 1.** The answer is a prefix of every string, so in particular it is a prefix of `strs[0]`.
The only question is how long it is.

**Hint 2.** Instead of trying whole candidate prefixes, compare one position at a time: is
character 0 the same in every string? Then character 1? Stop at the first position where they
disagree.

**Hint 3.** A string can also run out before the others disagree. Position `j` belongs to the
prefix only if `j` is inside every string and every string has the same character there.

**Hint 4.** Loop `j` over the characters `ch` of `strs[0]`. For each string `word`, if
`j == len(word)` or `word[j] != ch`, return `strs[0][:j]`. If the loop finishes, all of `strs[0]`
is the answer.
