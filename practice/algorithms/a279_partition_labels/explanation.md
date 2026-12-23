## Understand the problem

We cut the string into consecutive pieces, and every letter must live in exactly one piece: all
copies of `a` together, all copies of `b` together, and so on. Among the ways to do that, we want
the most pieces, and we return their lengths.

| `s` | Answer | Why |
|---|---|---|
| `"abacdcdeff"` | `[3, 4, 1, 2]` | `"aba"`, `"cdcd"`, `"e"`, `"ff"` |
| `"racecar"` | `[7]` | the first `r` and the last `r` tie the whole string together |
| `"abc"` | `[1, 1, 1]` | no letter repeats |
| `"zzzz"` | `[4]` | one letter, one piece |
| `"abcadbe"` | `[6, 1]` | `a` reaches index 3, then `b` drags the piece on to index 5 |

The last row shows the trap: the first piece isn't just "from the first `a` to the last `a`".
Every letter inside that stretch brings its own last copy along, which can push the end further.

## Brute force: try every cut

A cut between `s[:p]` and `s[p:]` is allowed when no letter appears on both sides. Cutting at
every allowed place gives a valid answer (no letter is split, because no cut separates two of its
copies), and the most pieces, since any valid answer can only cut at allowed places.

Checking each place directly, with `set(s[:p]).isdisjoint(s[p:])`, costs O(n) per place:
**O(n²)** overall. Another common slow version finds each letter's last copy with `s.rindex(ch)`
for every index, which also scans the string over and over.

## The key insight: each letter is an interval

Mark each letter by the stretch from its first copy to its last copy. A piece must contain each
letter's stretch whole, so overlapping stretches end up in the same piece, and a cut is allowed
exactly where no stretch crosses it. So the pieces are the stretches
[merged](#/algo/learn/patterns/intervals), as in
[Merge Intervals](#/algo/problem/a16_merge_intervals). For Example 1 (each stretch is drawn from
its first index up to just past its last):

```intervals
letters: [0,3] [1,2] [3,6] [4,7] [7,8] [8,10]
pieces: [0,3] [3,7] [7,8] [8,10]
caption: a, b, c, d, e, f; overlapping stretches merge into one piece
```

We don't even need to build the intervals. The letters come in order of their first copy as we
scan, which is the "sorted by start" order merging needs. So scan left to right and keep `end`,
the furthest last copy of any letter seen in the current piece:

- At index `i`, the piece must reach `last[s[i]]`: `end = max(end, last[s[i]])`.
- When `i == end`, every letter seen since the piece started has its last copy at or before `i`.
  No letter crosses a cut here, so cut.

A first pass records `last`, each letter's final index. On Example 1:

```array
label: s
values: a b a c d c d e f f
pointers: i=0 end=2
highlight: 0
caption: i = 0: the last a is at 2, so the piece must reach index 2
---
label: s
values: a b a c d c d e f f
pointers: i=2 end=2
highlight: 0..2
caption: i = 2: b ended at 1, a at 2, nothing pushed further: cut, length 3
---
label: s
values: a b a c d c d e f f
pointers: i=4 end=6
highlight: 3..4
caption: i = 4: c needs index 5, then d needs index 6
---
label: s
values: a b a c d c d e f f
pointers: i=6 end=6
highlight: 3..6
caption: i = 6: cut, length 4; then "e" (length 1) and "ff" (length 2)
```

### Why cutting at the first chance is safe

Two facts make the greedy right:

- **Every cut it makes is allowed.** At `i == end`, every letter in the piece has its last copy
  at or before `i`, so none of them appears again after the cut.
- **It never skips an allowed cut.** At any index `j` before `end`, some letter already seen has
  its last copy after `j` (that's how `end` got past `j`), so cutting at `j` would split it.

So the greedy cuts at exactly the allowed places, which the brute force showed is the best
possible answer. There is no trade-off to weigh: cutting early never costs a later cut, because
whether a place is allowed doesn't depend on any other cut.

## The solution

```solution
```

The dictionary comprehension leans on later entries overwriting earlier ones: after it, each
letter maps to its last index. With only lowercase letters, a list of 26 works as well, which is
what the Java and C++ versions use.

**What to watch for.**

- **Length, not index.** A piece from `start` to `end` has `end - start + 1` letters, and the
  next piece starts at `i + 1`.
- **Update `end` before testing `i == end`**, so the current letter's last copy counts.
- **Compute `last` once, up front.** Calling `s.rindex(ch)` inside the loop gives the same answer
  in O(n²). Because the scan runs in fast C code, it may well pass tests, but it's the slow
  algorithm, and an interviewer will expect the O(n) table. (These tests check correctness, not
  speed, for that reason.)

## Complexity

- **Time: O(n).** Two passes: one to fill `last`, one to cut.
- **Space: O(1)** besides the output: `last` has at most 26 entries.

## Pitfalls and variations

- **Using only the first letter's span.** In `"abcadbe"`, cutting after the last `a` (index 3)
  splits the `b`s.
- **Returning the pieces instead of their lengths:** keep `start` and slice `s[start : i + 1]`.
- **Characters beyond lowercase letters:** use a dictionary for `last`, as the Python version does.
- **As intervals.** Building `[first, last]` per letter, sorting by start and merging works too.
  It's O(n + k log k) for `k` distinct letters, and it's the right shape when the "letters" are
  really arbitrary items with first and last appearances.
- **Fewest pieces with a size limit, or pieces of balanced length,** are different problems: the
  allowed cut positions are the same, but choosing among them becomes a
  [dynamic programming](#/algo/learn/dynamic-programming) or binary-search question.

See the [greedy pattern](#/algo/learn/patterns/greedy) for more rules of the form "commit at the
earliest safe moment", and [running state](#/algo/learn/patterns/running-state-in-one-pass) for
carrying one number (here, `end`) through a scan.
