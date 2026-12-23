## Understand the problem

Find the last run of non-space characters and return its length. Only the end of the string
matters, but the end may be padded with spaces.

| `s` | Answer | Why |
|---|---|---|
| `"practice makes perfect"` | 7 | `"perfect"` |
| `"  open the window   "` | 6 | trailing spaces are skipped |
| `"hello"` | 5 | no spaces: one word |
| `"a"` | 1 | the shortest possible input |
| `"   ab"` | 2 | spaces only before the word |
| `"ab   cd "` | 2 | several spaces between words |

Clarify: are tabs or newlines possible (here, no: only letters and spaces), and is there always a
word (yes)? Without that guarantee, an all-space string should return 0.

## Brute force: split into words

Python's `split()` with no argument splits on runs of whitespace and drops empty pieces, so this is
correct:

```python
def lengthOfLastWord(self, s: str) -> int:
    return len(s.split()[-1])
```

It takes **O(n)** time and **O(n)** extra space: it builds a list holding every word, only to
look at the last one. That's fine to mention first, and some interviewers stop there. Many ask
next: "Without `split`, and without extra memory?"

Watch out for `split(" ")` with an explicit separator: it keeps an empty string between every pair
of adjacent spaces, so `"ab   cd ".split(" ")` is `["ab", "", "", "cd", ""]`, and its last element
is the empty string. That's the classic bug in this problem.

> **Interview tip.** The tests can't tell the two approaches apart by speed: `split` runs at C
> speed and finishes 10^4 characters in microseconds. They check correctness only. The interviewer
> still expects the scan below, and the reason to give is
> [space](#/algo/learn/complexity/space-complexity): O(1) extra memory instead of a copy of the
> string.

## The key insight: scan from the end

The last word is the first word you meet when you read the string backwards. Start at the last
index and move left in two phases:

1. Skip spaces: they are padding after the last word.
2. Walk over non-space characters, counting them, until a space or the start of the string.

On `"  open the window   "`:

```array
label: s
values: _ _ o p e n _ t h e _ w i n d o w _ _ _
pointers: i=19
dim: 17..19
caption: phase 1: s[19] is a space, keep moving left
---
label: s
values: _ _ o p e n _ t h e _ w i n d o w _ _ _
pointers: i=16
highlight: 16
dim: 17..19
caption: s[16] = "w" is the end of the last word: end = 16
---
label: s
values: _ _ o p e n _ t h e _ w i n d o w _ _ _
pointers: i=10 end=16
highlight: 11..16
dim: 17..19
caption: phase 2 stops on the space at 10: the word is s[11..16], length 16 - 10 = 6
```

Phase 2 can also stop by running off the start, when the last word is the first character of the
string (`"hello"`, `"ab   "`). Then `i` ends at -1, and `end - i` is still the length.

```mermaid
flowchart LR
  A["i = len(s) - 1"] --> B{"s[i] is a space?"}
  B -- yes --> C["i -= 1"] --> B
  B -- no --> D["end = i"]
  D --> E{"i >= 0 and<br/>s[i] is not a space?"}
  E -- yes --> F["i -= 1"] --> E
  E -- no --> G["return end - i"]:::good
```

## The solution

```solution
```

Phase 1 needs no bounds check: there is at least one word, so a non-space character stops it before
`i` reaches -1. Phase 2 does need one, and it must come before the read. In Python, `s[-1]` is
legal (it is the last character), so a missing check doesn't fail at once. If the string starts
with the last word and ends in a space, as in `"ab "`, the loop would read `s[-1]`, find the space
and stop by luck. If it ends in a letter, as in `"ab"`, the loop would wrap around, count the word
again and then raise an `IndexError`. In Java or C++, the same mistake is an out-of-range read.

## Complexity

- **Time: O(t + k)**, where t is the number of trailing spaces and k the length of the last word.
  That is O(n) in the worst case (one long word, or a word followed by many spaces), but the scan
  never looks at the rest of the string.
- **Space: O(1)**: two indices.

## Pitfalls and variations

- **`split(" ")`** keeps empty strings for repeated spaces: the last piece can be `""`.
- **Forgetting the trailing spaces** returns 0 for `"window   "`.
- **Missing the start of the string**: [test](#/algo/learn/approach/test-it) on a one-word
  string with no spaces, like `"hello"`, where phase 2 runs off the left end.
- **Other whitespace** (a follow-up): use `s[i].isspace()` (Java: `Character.isWhitespace`) instead
  of comparing with `" "`.
- **Return the word, not its length:** `s[i + 1 : end + 1]`.
- **The k-th word from the end:** repeat the two phases k times. To reverse the order of all the
  words, see [Reverse Words in a String](#/algo/problem/a69_reverse_words_in_a_string), which
  uses the same skip-spaces, then read-a-word loop.
