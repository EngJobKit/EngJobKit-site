You are given a `pattern` of letters and a string `s` of words separated by single spaces. `s`
**follows** the pattern if each letter of the pattern stands for exactly one word, in order:

- every copy of a letter stands for the same word, and
- two different letters never stand for the same word.

So there must be exactly as many words as letters. Return `True` if `s` follows `pattern`, and
`False` otherwise.

**Example 1**

```
Input:  pattern = "abba", s = "red blue blue red"
Output: True
```

a stands for "red" and b for "blue".

```grid
rowlabels: pattern s
a b b a
red blue blue red
highlight: 0,0 0,3 1,0 1,3
caption: both a's line up with "red", both b's with "blue"
```

**Example 2**

```
Input:  pattern = "abc", s = "up up down"
Output: False
```

a and b would both stand for "up", but different letters need different words.

**Example 3**

```
Input:  pattern = "aaa", s = "go go stop"
Output: False
```

The third a lines up with "stop", but a already stands for "go".

**Example 4**

```
Input:  pattern = "ab", s = "hi there friend"
Output: False
```

Two letters can't stand for three words.

**Constraints**

- `1 <= len(pattern) <= 10^4`
- `1 <= len(s) <= 10^5`
- `pattern` consists of lowercase English letters.
- `s` consists of lowercase English letters and spaces. It has no leading or trailing spaces, and
  its words are separated by single spaces.
