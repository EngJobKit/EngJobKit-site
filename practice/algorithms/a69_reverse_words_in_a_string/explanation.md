## Understand the problem

Two jobs at once: reverse the order of the words, and normalize the spacing to exactly one space
between words with none at the ends. Characters inside a word keep their order.

| `s` | Answer | What it tests |
|---|---|---|
| `"practice makes progress"` | `"progress makes practice"` | the plain case |
| `"   rain   on the   roof  "` | `"roof the on rain"` | leading, trailing and repeated spaces |
| `"solo"` | `"solo"` | one word |
| `"  solo  "` | `"solo"` | one word, padded |
| `"Route 66 West"` | `"West 66 Route"` | digits and capitals are ordinary characters |

## Brute force: split, reverse, join

In Python the first answer is one line, and it's a good one to say out loud:

```python
def reverseWords(self, s: str) -> str:
    return " ".join(reversed(s.split()))
```

`split()` with no argument splits on runs of whitespace and drops empty pieces, so the spacing
takes care of itself. It is **O(n)** time and **O(n)** extra space (the list of words). There is no
slower approach to beat, and `split` runs at C speed, so the tests check correctness only. What the
interviewer asks next is the follow-up: do it without `split`, and in place.

Two ways to get this wrong:

- **`s.split(" ")`** with an explicit separator keeps an empty string for every extra space:
  `"a  b".split(" ")` is `["a", "", "b"]`, and the join puts the extra spaces back.
- **Prepending each word** (`result = word + " " + result`) copies the whole result every time:
  O(n²) for many short words. At 10^4 characters it's still quick, but say why you'd append to a
  list and join once instead.

## The key insight: reverse everything, then reverse each word

Reversing the whole string puts the words in the right order, but spells each of them backwards.
Reversing each word on its own then fixes the spelling. Both steps are the classic
[two pointers from both ends](#/algo/learn/patterns/two-pointers) swap, so they need no extra
memory when the characters can be changed in place.

```array
label: s
values: m a k e _ i t _ s o
caption: "make it so"; empty cells are spaces
---
label: s
values: o s _ t i _ e k a m
caption: step 1, reverse all: the word order is right, each word is backwards
---
label: s
values: s o _ i t _ e k a m
highlight: 0 1 3 4
caption: step 2, reverse each word: "os" becomes "so", "ti" becomes "it"
---
label: s
values: s o _ i t _ m a k e
highlight: 6..9
caption: and "ekam" becomes "make": "so it make"
```

The spaces still need squeezing. Do it during step 2, with a `write` index that trails a `read`
index: skip spaces with `read`, and at the start of each word write one space (unless it's the
first word), copy the word's characters forward to `write`, then reverse just the part written.
On `" ab  c "`, which is `" c  ba "` after step 1:

```array
label: s
values: _ c _ _ b a _
pointers: write=0 read=1
caption: skip the leading space: read stops on "c"
---
label: s
values: c c _ _ b a _
pointers: write=1 read=2
highlight: 0
caption: copy "c" to the front. Cells from write on are leftovers
---
label: s
values: c _ b a b a _
pointers: write=4 read=6
highlight: 1..3
caption: skip two spaces, write one, then copy "ba"
---
label: s
values: c _ a b b a _
pointers: write=4 read=6
highlight: 2 3
caption: reverse the copied word. The answer is the first 4 cells: "c ab"
```

Writing never overwrites anything unread: `write` starts equal to `read`, each word copies as many
characters as it reads, and the one space written between two words replaces at least one space
that `read` skipped.

```mermaid
flowchart TD
  R["reverse all of s"] --> L{"read < n?"}
  L -- no --> E["answer = s[0 : write]"]:::good
  L -- yes --> S{"s[read] is a space?"}
  S -- yes --> K["read += 1"] --> L
  S -- no --> W["if write > 0: one space"]
  W --> C["copy the word to write"]
  C --> V["reverse the copied word"] --> L
```

## The solution

```solution
```

In Python the string must first become a list, because `str` is immutable; that list is O(n)
extra memory, so in Python this is a demonstration of the algorithm rather than a space saving.
The C++ solution beside it does exactly the same steps on the `std::string` itself, which is
mutable, and that's the real O(1)-space answer to the follow-up. Java's `String` is immutable too,
so it works on a `char[]` copy.

## Complexity

- **Time: O(n).** Step 1 touches each character once. In step 2, `read` passes over each
  character once, each word is copied once, and each copied word is reversed once.
- **Space: O(1) extra** when the string is mutable (C++, or a character array). O(n) in Python
  and Java, for the mutable copy; see [space complexity](#/algo/learn/complexity/space-complexity)
  for how to state that honestly.

## Pitfalls and variations

- **A space before the first word.** Write the separator only when `write > 0`.
- **Forgetting the last word.** Versions that reverse a word when they reach the space after it
  miss the final word if the string doesn't end in a space. Reversing each word as soon as it is
  copied avoids that.
- **Returning the whole buffer.** Everything from `write` on is leftover characters: return the
  first `write`, or `resize` in C++.
- **Words already single-spaced, in a character array** (Reverse Words in a String II): only the
  two reversals are needed, no compaction.
- **Rotate an array by k** uses the same trick: reverse everything, then reverse the first k
  elements and the rest separately.
- **Reverse the characters of each word but keep the word order:** only step 2.
- **The last word alone:** [Length of Last Word](#/algo/problem/a67_length_of_last_word) reads it
  from the right with the same skip-spaces, then read-a-word loop.
