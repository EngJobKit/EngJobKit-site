**Hint 1.** Split `s` into a list of words first. If the number of words isn't the number of
letters, you're done. Otherwise the i-th letter pairs with the i-th word.

**Hint 2.** Comparing every pair of positions (equal letters exactly where the words are equal)
is O(n²). Instead, walk the pairs once and remember, in a dict, which word each letter stands for.

**Hint 3.** One dict catches a letter that stands for two different words, but not two letters
that stand for the same word (`"ab"` and `"up up"`). What would catch that?

**Hint 4.** Keep a second dict from word to letter. At each pair, if the letter already has a
word and it isn't this one, or the word already has a letter and it isn't this one, return
`False`. This is [Isomorphic Strings](#/algo/problem/a75_isomorphic_strings) with words in place
of one of the strings.
