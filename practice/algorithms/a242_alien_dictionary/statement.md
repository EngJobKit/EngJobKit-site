An alien language writes with the lowercase English letters, but its alphabet puts them in an
order of its own, which you don't know. You are given `words`, a list said to be sorted in that
language's dictionary order. Work out the alphabet.

Dictionary order compares two words letter by letter. At the first position where they differ, the
word whose letter comes earlier in the alphabet comes first. If one word runs out before any
difference (it is a prefix of the other), the shorter word comes first. Equal words may sit side by
side.

Return a string that holds every letter appearing in `words` exactly once, in an order under which
`words` is sorted. If several orders work, return any of them: the tests accept every valid one. If
no order works, return `""`.

**Example 1**

```
Input:  words = ["mup", "mul", "um", "pl"]
Output: "mupl"
```

Each pair of neighbouring words gives one fact. `"mup"` before `"mul"` first differ at `p` and `l`,
so `p` comes before `l`. `"mul"` before `"um"` puts `m` before `u`, and `"um"` before `"pl"` puts
`u` before `p`. Only one order fits all three facts:

```mermaid
flowchart LR
  m((m)) --> u((u))
  u --> p((p))
  p --> l((l))
```

**Example 2**

```
Input:  words = ["xy", "xz", "zy"]
Output: "xyz"
```

The facts are `y` before `z` and `x` before `z`. Nothing says how `x` and `y` compare, so `"yxz"`
is just as correct.

**Example 3**

```
Input:  words = ["note", "no"]
Output: ""
```

`"no"` is a prefix of `"note"`, so in every alphabet it comes first. A list with `"note"` before
`"no"` can't be sorted.

**Example 4**

```
Input:  words = ["ka", "ak", "kk"]
Output: ""
```

The first pair says `k` comes before `a`, and the second says `a` comes before `k`. Both can't hold.

**Constraints**

- `1 <= len(words) <= 5000`
- `1 <= len(words[i]) <= 100`
- Each `words[i]` consists of lowercase English letters.
