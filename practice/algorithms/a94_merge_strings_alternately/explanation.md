## Understand the problem

Letters come in turns, `word1` first. Once a word is used up, the other word's remaining letters
follow in their original order.

| `word1` | `word2` | Answer | Why |
|---|---|---|---|
| `"ace"` | `"bdf"` | `"abcdef"` | equal lengths: pure alternation |
| `"hi"` | `"there"` | `"htihere"` | `word1` runs out; `"ere"` follows |
| `"wxyz"` | `"q"` | `"wqxyz"` | `word2` runs out after one letter |
| `"abc"` | `"abc"` | `"aabbcc"` | equal letters are still taken in turn |

The result always has `len(word1) + len(word2)` letters. The edge to watch is the unequal lengths:
the loop must not read past the end of the shorter word, and must not stop before the end of the
longer one.

## The first draft: add one letter at a time

The direct translation of the statement keeps a result string and adds to it:

```python
merged = ""
for i in range(max(len(word1), len(word2))):
    if i < len(word1):
        merged += word1[i]
    if i < len(word2):
        merged += word2[i]
```

The logic is right. The cost depends on the language. Python and Java strings are immutable, so
`merged += letter` may build a new string and copy everything so far: 1 + 2 + ... + n copies,
which is **O(n²)**. CPython often avoids the copy by growing the string in place when nothing else
refers to it, but that's an implementation detail, not a promise. In Java, `+=` on a `String`
inside a loop is a well-known quadratic trap.

## The key insight: one index, a buffer, and the longer length

Two observations make it clean and linear:

- **One index serves both words**, since letter `i` of each comes out at step `i`. Run it to the
  *longer* length, and check `i < len(word)` before reading each word: the shorter word stops
  contributing and the longer one carries on alone. This is a simple case of
  [one pointer per sequence](#/algo/learn/patterns/two-pointers).
- **Build into a buffer** (a Python list, a Java `StringBuilder`) and turn it into a string once
  at the end. Appending to a buffer is
  [amortized O(1)](#/algo/learn/complexity/amortized-analysis), so the whole build is O(n).

Example 2, with `i` moving through both words. Step 0 takes `h` and then `t`:

```array
label: word1
values: h i
pointers: i=1
---
label: word2
values: t h e r e
pointers: i=1
---
label: merged
values: h t i h
caption: step 1: take i, then h
---
label: word1
values: h i
pointers: i=2
dim: 0 1
---
label: word2
values: t h e r e
pointers: i=2
---
label: merged
values: h t i h e
caption: step 2: word1 is used up, so only word2's e
```

Steps 3 and 4 add `r` and `e` the same way, giving `"htihere"`.

## The solution

```solution
```

`"".join(letters)` makes one pass over the pieces, so the final string costs O(n) to build. The two
`if` checks run in that order on every step, which is what puts `word1`'s letter first.

A Pythonic version alternates over the common length with `zip` and then adds both tails; one tail
is always empty:

```python
k = min(len(word1), len(word2))
return "".join(a + b for a, b in zip(word1, word2)) + word1[k:] + word2[k:]
```

## Complexity

- **Time: O(m + n).** Each letter is appended once, and the join is one more pass.
- **Space: O(m + n)** for the result, which the problem asks for. Nothing else grows with the
  input.

The tests check correctness only. Every sensible solution is linear in Python, and the words are
short, but an interviewer will still notice `+=` on a Java `String` in a loop.

## Pitfalls and variations

- **Looping to the shorter length** and forgetting the tail: `"hi"` and `"there"` would give
  `"htih"`.
- **Looping to the longer length without the bounds checks**: an `IndexError` in Python, an
  exception in Java, undefined behavior in C++.
- **Starting with `word2`.** The order matters: `word1`'s letter comes first at every step.
- **Merge k strings in turn:** keep one index and loop over the strings at each step, skipping the
  ones already used up. That's O(total length + k · longest).
- **Merge two sorted lists** is the cousin where the next item depends on the values, not on whose
  turn it is; see [Merge k Sorted Lists](#/algo/problem/a42_merge_k_sorted_lists).
