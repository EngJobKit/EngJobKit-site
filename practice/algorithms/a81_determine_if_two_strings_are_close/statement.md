You can change a string with two operations, as many times as you like and in any order:

- **Operation 1:** swap the characters at any two positions. For example, `"abcd"` can become
  `"adcb"`.
- **Operation 2:** pick two letters that both occur in the string, and turn every copy of the first
  into the second and every copy of the second into the first. For example, swapping a and c turns
  `"aacb"` into `"ccab"`.

Two strings are **close** if one can be turned into the other this way. Given `word1` and `word2`,
return `True` if they are close, and `False` otherwise.

**Example 1**

```
Input:  word1 = "cab", word2 = "bca"
Output: True
```

Operation 1 alone can rearrange the letters in any order.

**Example 2**

```
Input:  word1 = "aaab", word2 = "abbb"
Output: True
```

Swap the letters a and b (operation 2) to get "bbba", then move the a to the front (operation 1).

```grid
collabels: a b
rowlabels: word1 word2
3 1
1 3
caption: the same letters, and the same counts once a and b trade places
```

**Example 3**

```
Input:  word1 = "abc", word2 = "abd"
Output: False
```

`word2` has a d, and no operation can create a letter that `word1` doesn't have.

**Example 4**

```
Input:  word1 = "aabbc", word2 = "abccc"
Output: False
```

The letters match, but `word1`'s counts are 2, 2 and 1 while `word2`'s are 1, 1 and 3. Neither
operation changes which counts a string has.

**Constraints**

- `1 <= len(word1), len(word2) <= 10^5`
- `word1` and `word2` consist of lowercase English letters.
