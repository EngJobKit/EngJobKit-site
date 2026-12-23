## Understand the problem

Every letter of the note needs its own copy in the magazine. Since the cut-out letters can be
rearranged, the order of the letters in either string doesn't matter: only how many of each
letter there are.

| `ransomNote` | `magazine` | Answer | Why |
|---|---|---|---|
| `"cab"` | `"abacus"` | True | each letter is there; extras are fine |
| `"aa"` | `"ab"` | False | the a is there, but only once |
| `"abc"` | `"ab"` | False | longer than the magazine: can't be built |
| `"noon"` | `"onion"` | True | two n's and two o's, exactly enough |
| `"z"` | `"abc"` | False | z isn't in the magazine at all |

Things to clarify: are upper and lower case the same letter? Do spaces in the note need letters
from the magazine? Here both strings are lowercase a to z only.

This is a one-sided version of [Valid Anagram](#/algo/problem/a28_valid_anagram): there, both
strings must have exactly the same counts; here the magazine only needs *at least* the note's
counts.

## Brute force: cross letters off

For each letter of the note, search the magazine for a copy that hasn't been used yet, and cross
it out. If some letter finds no copy, return `False`.

```array
label: magazine
values: a b a c u s
pointers: find=3
caption: note "cab": the c is at index 3, cross it off
---
label: magazine
values: a b a c u s
pointers: find=0
dim: 3
caption: the a: the first unused copy is at index 0
---
label: magazine
values: a b a c u s
pointers: find=1
dim: 0 3
caption: the b is at index 1: every letter found a copy, return True
```

```python
rest = list(magazine)
for ch in ransomNote:
    if ch not in rest:
        return False
    rest.remove(ch)  # removes the first copy
return True
```

It's correct, and the crossing off is what makes the counts come out right. But each search and
each removal scans the list: **O(n · m)** for a note of length n and a magazine of length m. Two
strings of 10^5 letters, arranged badly, need billions of steps.

## The key insight: compare counts

The searches keep answering the same question: how many copies of this letter are left? Count the
magazine **once** and keep the answer in a table. Then building the note is just spending from the
table:

> **Key idea.** The note can be built exactly when, for every letter, the note needs no more
> copies than the magazine has.

A [hash map](#/algo/learn/data-structures/hash-maps-and-sets) from letter to count is the natural
table (an array of 26 counts works too). Here is Example 2, `"letter"` from `"trellis"`:

```grid
collabels: e i l r s t
rowlabels: left
1 1 2 1 1 1
caption: count "trellis": one copy of each letter, two of l
---
collabels: e i l r s t
rowlabels: left
0 1 1 1 1 0
caption: the note's l, e and t each take one copy
---
collabels: e i l r s t
rowlabels: left
0 1 1 1 1 0
highlight: 0,5
caption: the second t finds its count at 0: return False
```

There's no need to finish the walk: the first letter that comes up short decides the answer.

An equivalent way to say it, with two tables: count both strings, then check that every letter's
count in the note is at most its count in the magazine.

```python
from collections import Counter


def can_construct(note: str, magazine: str) -> bool:
    need, have = Counter(note), Counter(magazine)
    return all(need[ch] <= have[ch] for ch in need)
```

## The solution

```solution
```

Why it works: each letter of the note takes one copy from the table, so after the walk the table
has given out exactly the note's counts. It refuses only when a letter's copies have all been
given out already, which happens exactly when the note needs more copies of that letter than the
magazine has.

The length check at the top is only a shortcut. A note longer than the magazine would fail anyway,
just later.

## Complexity

- **Time: O(n + m).** One pass over the magazine to count, one over the note to spend, with O(1)
  dict work per letter.
- **Space: O(1).** The table holds at most 26 keys however long the strings are. For an alphabet of
  k characters, it's O(k).

| Approach | Time | Extra space |
|---|---|---|
| Cross letters off | O(n · m) | O(m) |
| Sort both, then merge | O((n + m) log(n + m)) | O(n + m) |
| Count the magazine, spend the note | O(n + m) | O(1) for a fixed alphabet |

## Pitfalls and variations

- **Checking presence instead of counts.** `all(ch in magazine for ch in ransomNote)` accepts
  `"aa"` from `"ab"`. It's also O(n · m), since each `in` scans the magazine.
- **`str.count` inside a loop.** `ransomNote.count(ch) <= magazine.count(ch)` for every letter of
  the note is right but rescans both strings each time: O(n · (n + m)). Over `set(ransomNote)`
  (at most 26 letters) it's O(26 · (n + m)), which is fine; say why.
- **Requiring equal lengths**, as in Valid Anagram. Here the magazine may be longer.
- **Counting the wrong string.** If you count the note and subtract the magazine, the check
  becomes "no count stays above zero". Either way works; mixing the two doesn't.
- **A huge or streamed magazine.** Count the note instead (it's the smaller side), keep a
  `missing` total, and stop the moment it reaches zero, without reading the rest of the stream:

```python
from collections import Counter


def can_construct_from_stream(note: str, letters) -> bool:
    need = Counter(note)
    missing = len(note)  # letters of the note not found yet
    for ch in letters:
        if need[ch] > 0:  # a letter the note still needs
            need[ch] -= 1
            missing -= 1
            if missing == 0:
                return True
    return missing == 0
```

- **Whole words instead of letters** (build a note from words cut out of an article): the same
  count, with a dict keyed by word.
- The `missing` counter is also the core of
  [Minimum Window Substring](#/algo/problem/a30_minimum_window_substring), which looks for the
  shortest stretch of a string that contains all the letters of another. Counting with a dict is
  the [hashing pattern](#/algo/learn/patterns/hashing).
