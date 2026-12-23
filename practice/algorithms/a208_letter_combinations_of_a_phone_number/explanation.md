## Understand the problem

Each digit stands for one of the letters on its key, and the choices are independent, so the
strings are every way to pick one letter per digit, kept in the order of the digits. Their number
is the product of the key sizes: 3 for most keys, 4 for 7 (`pqrs`) and 9 (`wxyz`).

| `digits` | Letters per digit | Strings |
|---|---|---|
| `"7"` | 4 | 4 |
| `"43"` | 3 × 3 | 9 |
| `"79"` | 4 × 4 | 16 |
| `"5678"` | 3 × 3 × 4 × 3 | 108 |
| `"9797"` | 4 × 4 × 4 × 4 | 256 |

Things to say out loud:

- **An empty input gives an empty list.** Mathematically there is one way to choose nothing (the
  empty string), but the problem asks for `[]`, and this is the case most solutions get wrong.
- **A digit can repeat**: `"22"` gives `aa`, `ab`, ..., `cc`, nine strings.
- **The output is exponential** in the number of digits, up to 4ⁿ strings of `n` letters, which is
  why `n` is small.

## Brute force: one loop per digit

For a fixed number of digits the answer is nested loops, one per digit:

```python
def two_digits(keys, digits):
    out = []
    for a in keys[int(digits[0])]:
        for b in keys[int(digits[1])]:
            out.append(a + b)
    return out
```

That only handles two digits. Writing a version for each length, or a chain of `if`s, is what
the problem wants you to get past. (A truly brute-force alternative, trying all 26ⁿ strings of
`n` letters and keeping those that match, builds 456,976 strings for four digits to return at
most 256.)

## The key insight: one recursive call per digit

A nested loop is "for each letter of this digit, do the rest". A recursive call says the same
thing without fixing how many levels there are. `backtrack(i)` loops over the letters of digit
`i`, puts each one in the path, and calls `backtrack(i + 1)` to do the rest; when `i` reaches the
end of `digits`, the path is a finished string.

The calls form a tree with one level per digit. For `"43"`, with the branch under `g` drawn in
full:

```mermaid
flowchart TD
  R["(empty)"] -->|g| G["g"]
  R -->|h| H["h<br/>3 below"]:::muted
  R -->|i| I["i<br/>3 below"]:::muted
  G -->|d| GD["gd"]:::good
  G -->|e| GE["ge"]:::good
  G -->|f| GF["gf"]:::good
```

The path works like the wheels of an odometer: the last letter turns fastest, and when it has
gone through its whole key, the letter before it moves on by one:

```array
label: path
values: g d
indices: false
caption: record "gd"
---
label: path
values: g e
indices: false
highlight: 1
caption: pop d, choose e: record "ge"
---
label: path
values: g f
indices: false
highlight: 1
caption: pop e, choose f: record "gf"
---
label: path
values: h d
indices: false
highlight: 0 1
caption: f was the last letter of 3, so pop it and g, choose h, then d again
```

This is [backtracking](#/algo/learn/patterns/backtracking) at its simplest: every path is an
answer, so there is nothing to prune and nothing to deduplicate. The only rule is that a path is
recorded when it holds one letter per digit.

**Without recursion.** The same strings can be built a digit at a time: start with `[""]`, and
for each digit replace the list with every string extended by every letter of that key.

```python
def letterCombinations(self, digits: str) -> list[str]:
    if not digits:
        return []
    out = [""]
    for d in digits:
        out = [s + letter for s in out for letter in KEYS[int(d)]]
    return out
```

For `"43"`, the list goes `[""]`, then `["g", "h", "i"]`, then the nine strings. It builds each
level in full before the next, where the recursion finishes one string at a time; the output is
the same.

## The solution

```solution
```

**Why it's correct.** Every string is reached: at depth `i` the loop offers every letter of
digit `i`, so any choice of one letter per digit is a path from the top to a leaf. Two different
paths pick a different letter for some digit, so no string is recorded twice.

**What to watch.** The early return for empty `digits`. Without it, `backtrack(0)` finds `i`
already equal to `len(digits)` and records `""`, returning `[""]` instead of `[]`.

## Complexity

Let `n = len(digits)`.

- **Time: O(n · 4ⁿ).** There are at most 4ⁿ strings, and building each one with `"".join` takes
  O(n). The calls above the leaves are fewer than the leaves (each key has at least 3 letters),
  so they don't change the bound.
- **Space: O(n)** for the path and the call stack, besides the output, which takes O(n · 4ⁿ).

With at most four digits even the slowest correct approach finishes in a blink, so the tests
check only the answers. The interviewer still wants the recursion (or the list-building loop),
and the bound above.

## Pitfalls and variations

- **Returning `[""]` for an empty input.** It's the most common failure on this problem.
- **Mapping digits to the wrong key.** `keys[int(d)]` with a list that starts at digit 0 (two
  empty entries first) avoids an off-by-two; a dict from `"2"` to `"abc"` works too.
- **Building the path with `path + letter` strings** is correct and common. Each step copies the
  string, O(n), which is no worse here since the strings are at most four letters long.
- **Follow-up: keep only real words.** Put the dictionary in a [trie](#/algo/learn/data-structures/tries)
  and walk it alongside the recursion: a prefix that starts no word stops its branch at once. That
  is the pruning [Word Search II](#/algo/problem/a50_word_search_ii) does on a grid.
- **Follow-up: which words in a list match these digits?** Turn the search around: map each word
  to its digits (`"good"` becomes `"4663"`) and compare, O(total letters), with no listing at all.
- **Follow-up: just the count.** Multiply the key sizes, O(n).
