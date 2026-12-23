## Understand the problem

We may flip bits of `a` and `b`, one at a time, until `a | b == c`, and we want the fewest flips.
The key fact is that OR has no carries: bit `i` of `a | b` depends only on bit `i` of `a` and bit
`i` of `b`. A flip changes one bit of one number, so it changes one column and nothing else.
Fixing one column can never break or help another.

So the problem splits into one tiny problem per bit column. Each column has a bit of `a`, a bit of
`b` and a target bit of `c`, eight combinations in all:

| bit of `c` | bit of `a` | bit of `b` | flips | why |
|---|---|---|---|---|
| 1 | 0 | 0 | 1 | set either one |
| 1 | 0 | 1 | 0 | already 1 |
| 1 | 1 | 0 | 0 | already 1 |
| 1 | 1 | 1 | 0 | already 1 (clearing one would only cost more) |
| 0 | 0 | 0 | 0 | already 0 |
| 0 | 0 | 1 | 1 | clear `b` |
| 0 | 1 | 0 | 1 | clear `a` |
| 0 | 1 | 1 | 2 | clear both: OR is 1 if either is |

Example 2, `a = b = 5` and `c = 2`, column by column:

```grid
collabels: 2 1 0
rowlabels: "a = 5" "b = 5" "c = 2" flips
1 0 1
1 0 1
0 1 0
2 1 2
highlight: 3,0 3,2
caption: where c has a 0 and both a and b have a 1, it takes two flips
```

Cases to [check with the interviewer](#/algo/learn/approach/clarify-and-work-examples) or on your
own:

- **Already equal**: 0 flips (Example 3).
- **`c = 0`**: every 1 in `a` and in `b` must go.
- **`a = b = 0`**: every 1 of `c` costs one flip.
- **`a` or `b` is longer than `c`**: `a = 8`, `b = 0`, `c = 1` needs two flips, one to set bit 0
  and one to clear bit 3, which lies above every 1 of `c`.

## Brute force: try every pair

Without the column view, you'd search over the pairs `(a', b')` with `a' | b' == c` and take the
cheapest, where turning `a` into `a'` costs one flip per bit where they differ: the number of 1s
in `a ^ a'`. Every 1 of `c` can come from `a'`, from `b'` or from both, so there are 3^k pairs for
a `c` with k ones: up to 3^29, about 7 · 10^13, for values up to 10^9. That's hopeless, and it
doesn't need to be done, because the columns don't interact.

## The key insight: add up the columns

The cheapest total is the sum of the cheapest fix in every column, a
[greedy](#/algo/learn/patterns/greedy) choice that's safe because the columns are independent.
The table collapses to two rules:

- **`c` has a 1**: 1 flip if both `a` and `b` have a 0, else 0.
- **`c` has a 0**: one flip for every 1 among `a` and `b`: 0, 1 or 2.

Walk the columns from bit 0 upward: read the lowest bit of each number with `& 1` (a
[mask](#/algo/learn/data-structures/masks)), add the column's cost, then shift all three right by
one. Example 1, `a = 10`, `b = 3`, `c = 6`:

```grid
collabels: 3 2 1 0
rowlabels: "a = 10" "b = 3" "c = 6" flips
1 0 1 0
0 0 1 1
0 1 1 0
_ _ _ 1
highlight: 0,3 1,3 2,3
caption: bit 0: c wants 0 and b has a 1: clear it. Total 1
---
collabels: 3 2 1 0
rowlabels: "a = 10" "b = 3" "c = 6" flips
1 0 1 0
0 0 1 1
0 1 1 0
_ _ 0 1
highlight: 0,2 1,2 2,2
dim: 0,3 1,3 2,3
caption: bit 1: c wants 1 and both have one already. Total 1
---
collabels: 3 2 1 0
rowlabels: "a = 10" "b = 3" "c = 6" flips
1 0 1 0
0 0 1 1
0 1 1 0
_ 1 0 1
highlight: 0,1 1,1 2,1
dim: 0,2 0,3 1,2 1,3 2,2 2,3
caption: bit 2: c wants 1 and neither has it: set one. Total 2
---
collabels: 3 2 1 0
rowlabels: "a = 10" "b = 3" "c = 6" flips
1 0 1 0
0 0 1 1
0 1 1 0
1 1 0 1
highlight: 0,0 1,0 2,0
dim: 0,1 0,2 0,3 1,1 1,2 1,3 2,1 2,2 2,3
caption: bit 3: c wants 0 and a has a 1: clear it. Total 3
```

## The solution

```solution
```

**Why it works.** Every column must end with `a`'s bit OR `b`'s bit equal to `c`'s bit, and the
table gives the fewest flips that achieve it in each column. No flip serves two columns, so no
solution can beat the sum of the per-column minimums, and making the cheapest fix in every column
achieves it.

The loop runs while **any** of the three numbers has bits left. Stopping when `c` reaches 0 is the
classic bug: it misses the 1s of `a` or `b` above the highest 1 of `c`, all of which need clearing.

## Complexity

- **Time: O(log M)**, where M is the largest of the three: one step per bit, about 30 for values
  up to 10^9.
- **Space: O(1)**.

No time limit can separate this from anything slower that a solver would write, so the tests
check correctness only. What an interviewer looks for is the observation that columns are
independent, and the two-flip case.

## The same count in one line

Two masks find the costly columns directly:

- `(a | b) ^ c` has a 1 in every column where the OR is wrong. Each of those needs at least one
  flip.
- `a & b & ~c` has a 1 where `c` wants a 0 but both `a` and `b` have a 1. Each of those needs a
  second flip.

```python
def min_flips_with_masks(a: int, b: int, c: int) -> int:
    return ((a | b) ^ c).bit_count() + (a & b & ~c).bit_count()
```

`int.bit_count()` needs Python 3.10; `bin(x).count("1")` works anywhere, and Java has
`Integer.bitCount`, C++20 `std::popcount`. On Example 2, `(5 | 5) ^ 2` is `111`, three columns
wrong, and `5 & 5 & ~2` is `101`, two of them doubly wrong: 3 + 2 = 5. The loop is easier to
explain; the one-liner shows you can think in whole masks.

## Pitfalls and variations

- **Stopping at `c == 0`.** `a = 8, b = 0, c = 1` would return 1 instead of 2.
- **One flip where both bits are 1 and `c` has 0.** Both must be cleared: Example 2 returns 3
  instead of 5 with this bug.
- **Clearing extra bits when `c` has a 1.** If both `a` and `b` have it, leave them: there's no
  requirement that only one does.
- **Precedence in Java and C++.** `a & 1 == 1` parses as `a & (1 == 1)`. Bracket bit tests:
  `(a & 1) == 1`.
- **Variation: make `a & b == c`.** The rules swap: where `c` has a 1, both bits must be 1 (one
  flip per 0); where `c` has a 0, one 0 is enough (1 flip only if both are 1).
- **Variation: make `a ^ b == c`.** Every wrong column takes exactly one flip of either number, so
  the answer is the number of 1s in `a ^ b ^ c`.
- **Variation: flips to turn `x` into `y`.** The number of 1s in `x ^ y`, the Hamming distance.

Another problem where each bit column is handled on its own is
[Single Number II](#/algo/problem/a291_single_number_ii); the operators and masks are in
[bit manipulation](#/algo/learn/data-structures/bit-manipulation).
