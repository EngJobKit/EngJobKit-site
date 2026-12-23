## Understand the problem

A renaming has two rules, and both matter:

1. **Consistent:** every copy of a character in `s` gets the same new name.
2. **One-to-one:** two different characters of `s` never get the same new name.

Another way to say it: the two strings have the same *shape*. Positions that hold equal characters
in `s` hold equal characters in `t`, and positions that hold different characters in `s` hold
different characters in `t`.

| `s` | `t` | Answer | Why |
|---|---|---|---|
| `"noon"` | `"abba"` | True | n→a, o→b |
| `"seen"` | `"sean"` | False | e would need two new names (rule 1) |
| `"dog"` | `"egg"` | False | o and g would share the name g (rule 2) |
| `"ab"` | `"ba"` | True | a→b and b→a: swapping is a renaming |
| `"abc"` | `"abc"` | True | everything renamed to itself |
| `"Aa"` | `"bb"` | False | A and a are different characters |

The strings always have the same length here. If they could differ, the answer would be `False`
at once.

## Brute force: compare every pair of positions

The shape definition gives a direct check: for every pair of positions `i < j`, `s[i] == s[j]`
must hold exactly when `t[i] == t[j]`.

```python
n = len(s)
for i in range(n):
    for j in range(i + 1, n):
        if (s[i] == s[j]) != (t[i] == t[j]):
            return False
return True
```

It is obviously correct, and **O(n²)**: for strings of 5 × 10^4 characters, that's 1.25 billion
pairs. All that work keeps asking one question about the past: which character was this one
paired with before?

## The key insight: remember each character's partner

Walk the strings together and record each pairing in a
[hash map](#/algo/learn/data-structures/hash-maps-and-sets). A dict from characters of `s` to
characters of `t` enforces rule 1: when a character of `s` comes back, its partner must be the same
as last time.

One dict is not enough. In `"dog"` and `"egg"`, every character of `s` keeps a single partner
(d→e, o→g, g→g), yet two of them are renamed to g:

```mermaid
flowchart LR
  subgraph S [s]
    direction TB
    sd(("#nbsp;d#nbsp;"))
    so(("#nbsp;o#nbsp;"))
    sg(("#nbsp;g#nbsp;"))
  end
  subgraph T [t]
    direction TB
    te(("#nbsp;e#nbsp;"))
    tg(("#nbsp;g#nbsp;")):::bad
  end
  sd --> te
  so --> tg
  sg --> tg
```

Rule 2 is rule 1 seen from `t`'s side, so the fix is a second dict, from `t` back to `s`. At each
position, the pair `(s[i], t[i])` must agree with both dicts:

```grid
rowlabels: s t
d o g
e g g
highlight: 0,0 1,0
caption: d and e are both new: record d→e and e→d
---
rowlabels: s t
d o g
e g g
dim: 0,0 1,0
highlight: 0,1 1,1
caption: o and g are both new: record o→g and g→o
---
rowlabels: s t
d o g
e g g
dim: 0,0 1,0 0,1 1,1
highlight: 0,2 1,2
caption: g in s is new, but g in t already belongs to o: return False
```

And a success, Example 1:

```grid
rowlabels: s t
n o o n
a b b a
highlight: 0,2 1,2
caption: i = 2: o→b and b→o were recorded at i = 1, so the pair agrees
---
rowlabels: s t
n o o n
a b b a
highlight: 0,3 1,3
caption: i = 3: n→a and a→n agree too: the walk finishes, return True
```

## The solution

```solution
```

Why it works: the forward dict guarantees each character of `s` is always renamed the same way
(rule 1), and the backward dict guarantees no character of `t` is the new name of two different
characters (rule 2). A pairing that passes both checks at every position is a renaming that turns
`s` into `t`. And if a renaming exists, every pair agrees with it, so neither check ever fails.

## Other ways to write it

**Compare shapes.** Replace every character by the index where it first appears: `"noon"` and
`"abba"` both become `[0, 1, 1, 0]`. Two strings are isomorphic exactly when their shapes match.

```python
def shape(text: str) -> list[int]:
    first: dict[str, int] = {}
    return [first.setdefault(ch, i) for i, ch in enumerate(text)]
```

The one-liner `[s.index(c) for c in s] == [t.index(c) for c in t]` builds the same shapes, but
`str.index` scans from the start of the string every time, so it's O(n²) in the worst case (for
example, half a's then half b's). The scan runs in C, so the tests here can't reliably catch it,
but an interviewer will ask about its cost. Build the shape with a dict, as above.

**Count distinct pairs.** `len(set(s)) == len(set(zip(s, t))) == len(set(t))` is also correct:
there are as many distinct pairs as distinct characters of `s` exactly when each character of `s`
has one partner (rule 1), and as many as distinct characters of `t` exactly when each character of
`t` has one partner (rule 2).

## Complexity

- **Time: O(n).** One pass, with O(1) dict work per position.
- **Space: O(1).** Each dict holds at most one entry per distinct character, and there are only 95
  printable ASCII characters. For an alphabet of k characters, it's O(k).

| Approach | Time | Extra space |
|---|---|---|
| Compare every pair of positions | O(n²) | O(1) |
| `str.index` shapes | O(n²) worst case | O(n) |
| Two dicts | O(n) | O(k) |
| Shapes built with a dict | O(n) | O(n) |

## Pitfalls and variations

- **Only one dict.** It accepts `"dog"` and `"egg"`, and `"ab"` and `"cc"`. Test with an example
  where two characters of `s` collapse into one.
- **Comparing distinct counts alone.** `len(set(s)) == len(set(t))` holds for `"aab"` and `"abb"`,
  which aren't isomorphic. It is a necessary condition, not a sufficient one.
- **A set of used characters instead of the backward dict** works too: a new character of `s` may
  not take a partner that's already used.
- **Last-seen positions.** Another classic: keep, for each character, the last index where it
  appeared in its string. At every `i`, the last positions of `s[i]` and `t[i]` must be equal
  before updating both to `i`.
- **Unicode** strings rule out fixed-size arrays (a dict handles any character).
- **Group strings by shape** (find all the isomorphic groups in a list): use each word's shape, as
  a tuple, for a dict key, exactly as [Group Anagrams](#/algo/problem/a29_group_anagrams) uses
  sorted letters. That's [designing the key](#/algo/learn/patterns/hashing).
- **Words instead of characters:** [Word Pattern](#/algo/problem/a76_word_pattern) is the same
  two-dict check between letters and words.
