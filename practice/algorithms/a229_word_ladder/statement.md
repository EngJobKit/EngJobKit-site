A **word ladder** from `beginWord` to `endWord` is a sequence of words that starts with
`beginWord` and ends with `endWord`, where:

- each word differs from the one before it in exactly one letter (same length, one position
  changed), and
- every word after `beginWord` is in `wordList`. `beginWord` itself doesn't have to be.

Return the number of words in the **shortest** ladder, counting both ends, or `0` if there is no
ladder.

**Example 1**

```
Input:  beginWord = "cold", endWord = "warm",
        wordList = ["cord", "card", "ward", "warm", "worm", "word", "corm"]
Output: 5
```

One shortest ladder is `cold → cord → card → ward → warm`, five words.
`cold → cord → word → worm → warm` is another. No ladder can be shorter: `cold` and `warm` differ
in all four letters, and each step changes one.

**Example 2**

```
Input:  beginWord = "ape", endWord = "man",
        wordList = ["apt", "opt", "oat", "mat", "man", "map"]
Output: 6
```

`ape → apt → opt → oat → mat → man`. The only word one letter away from `ape` is `apt`, and from
there the ladder has to go the long way round.

**Example 3**

```
Input:  beginWord = "lead", endWord = "gold", wordList = ["load", "goad", "lend"]
Output: 0
```

`endWord` must be in `wordList`, and `"gold"` isn't, so there is no ladder.

**Example 4**

```
Input:  beginWord = "cat", endWord = "dog", wordList = ["bat", "bag", "dog", "fog"]
Output: 0
```

From `cat` you can reach `bat` and `bag`, but no listed word joins them to `dog` or `fog`.

**Constraints**

- `1 <= len(beginWord) <= 10`
- `len(endWord) == len(beginWord)`, and every word in `wordList` has that length too
- `1 <= len(wordList) <= 10^4`
- All words are lowercase English letters, the words in `wordList` are distinct, and
  `beginWord != endWord`.
