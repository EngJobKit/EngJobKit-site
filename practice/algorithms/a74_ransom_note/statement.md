You want to spell out the string `ransomNote` with letters cut out of the string `magazine`. Each
letter of `magazine` can be cut out and used at most once, and the cut-out letters can be
rearranged freely. Return `True` if `ransomNote` can be built this way, and `False` otherwise.

**Example 1**

```
Input:  ransomNote = "cab", magazine = "abacus"
Output: True
```

The note needs one c, one a and one b, and "abacus" has all three (plus a second a, a u and an s
that go unused).

**Example 2**

```
Input:  ransomNote = "letter", magazine = "trellis"
Output: False
```

"letter" needs two e's and two t's, but "trellis" has only one of each.

```grid
collabels: e l r t
rowlabels: need have
2 1 1 2
1 2 1 1
highlight: 1,0 1,3
caption: the note needs two e's and two t's; the magazine has one of each
```

**Example 3**

```
Input:  ransomNote = "noon", magazine = "onion"
Output: True
```

The note needs two n's and two o's, and "onion" has exactly two of each. Its i is left over.

**Constraints**

- `1 <= len(ransomNote), len(magazine) <= 10^5`
- Both strings consist of lowercase English letters.
