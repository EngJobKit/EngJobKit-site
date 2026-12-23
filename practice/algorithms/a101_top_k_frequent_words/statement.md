Given a list of strings `words` and an integer `k`, return the `k` words that appear most often.

List them from the most frequent to the least frequent. Words that appear equally often are
listed in alphabetical (lexicographic) order, so the answer is always unique.

**Example 1**

```
Input:  words = ["red", "blue", "red", "green", "blue", "red"], k = 2
Output: ["red", "blue"]
```

"red" appears three times, "blue" twice and "green" once.

**Example 2**

```
Input:  words = ["pear", "fig", "kiwi", "fig", "pear", "kiwi", "plum"], k = 3
Output: ["fig", "kiwi", "pear"]
```

"fig", "kiwi" and "pear" appear twice each and "plum" once. The three tied words come out in
alphabetical order.

```grid
rowlabels: word count
fig kiwi pear plum
2 2 2 1
highlight: 0,0 0,1 0,2 1,0 1,1 1,2
caption: three words tie at 2: alphabetical order settles their places
```

**Example 3**

```
Input:  words = ["b", "ab", "a", "ab", "b", "a"], k = 2
Output: ["a", "ab"]
```

All three words appear twice. In alphabetical order a word comes before any longer word that
starts with it, so "a" comes before "ab", and "ab" before "b".

**Constraints**

- `1 <= len(words) <= 2 * 10^4`
- `1 <= len(words[i]) <= 10`
- Every word consists of lowercase English letters.
- `1 <= k <=` the number of distinct words.

**Follow-up:** can you do it in O(n log k) time with O(n) extra space?
