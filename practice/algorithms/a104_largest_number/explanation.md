## Understand the problem

We choose an order for the numbers and glue their digits together. Every order uses the same
digits, so every result has the same length, and for strings of equal length "larger number" and
"later in alphabetical order" mean the same thing. So the whole question is the order.

The obvious orders fail:

| `nums` | Sort by value, largest first | Sort digit strings, Z to A | Right answer |
|---|---|---|---|
| `[9, 10]` | "109" | "910" | "910" |
| `[83, 8]` | "838" | "838" | "883" |
| `[5, 50, 56]` | "56505" | "56505" | "56550" |
| `[0, 0]` | "00" | "00" | "0" |

String order goes wrong when one piece is a prefix of another: `"83" > "8"` as strings, yet 8
should go first, because the digit after the 8 is better as another 8 (from "83" coming next)
than as a 3. And an all-zero input must print as "0".

## Brute force: try every order

```python
from itertools import permutations

best = max("".join(p) for p in permutations(str(x) for x in nums))
return best.lstrip("0") or "0"
```

The `max` over strings works because all the candidates have the same length. But there are n!
orders: 3.6 million for n = 10, and n can be 100. This is only useful as a checker.

## The key insight: decide each pair by trying both orders

Take any arrangement and look at two neighbouring pieces `a` and `b`. Swapping them changes only
the digits where they sit, so the whole number gets larger exactly when `b + a > a + b` (as
strings). In the best arrangement no swap can help, so every neighbouring pair must already
satisfy `a + b >= b + a`. That gives a rule for sorting: **`a` comes before `b` when
`a + b > b + a`**.

Example 4, starting from the order given:

```array
label: pieces
values: 9 87 8 0
highlight: 1 2
caption: reads 98780. Neighbours 87 and 8: "878" < "887", so 8 should be first
---
label: pieces
values: 9 8 87 0
highlight: 1 2
caption: swap them: 98870. Only that stretch changed, and it got larger
---
label: pieces
values: 9 8 87 0
caption: 9|8: "98" > "89", 8|87: "887" > "878", 87|0: "870" > "087". No swap helps
```

A sort needs more than a pairwise rule: it needs the rule to be **transitive** (if `a` goes before
`b` and `b` before `c`, then `a` goes before `c`), or the result can depend on the order the
sort happens to compare things. Here it is. Write `|a|` for the number of digits of `a`. Then
`a + b` as a number is `a · 10^|b| + b`, and a little algebra turns `a + b > b + a` into

```
a / (10^|a| - 1)  >  b / (10^|b| - 1)
```

The left side is the repeating decimal `0.aaaa...`: 5 / 9 = 0.555..., 56 / 99 = 0.5656....
So the rule compares each piece's endless repetition, one number per piece, and comparing
numbers is transitive. For Example 1:

```grid
rowlabels: piece repeats
56 5 50
5656… 5555… 5050…
highlight: 0,0 1,0
caption: order by the endless repetition: 56 first, then 5, then 50: "56550"
```

This also explains the prefix cases: 8 repeats as 888..., which beats 838383..., so 8 goes before
83.

## The solution

```solution
```

Why it's correct: after the sort, every neighbouring pair satisfies `a + b >= b + a`. Any other
order has some neighbouring pair `b, a` with `a + b > b + a`, and swapping it makes that order's
number larger; repeating this (it's a bubble sort under our rule) reaches the sorted order without
ever making the number smaller. So no order beats the sorted one. This is the
[exchange argument](#/algo/learn/patterns/greedy) that proves greedy choices.

What to watch for:

- **The comparison must return a sign**, not a boolean. Python's `cmp_to_key` wants a negative
  number for "a first", positive for "b first" and 0 for a tie. In C++, `sort` wants a strict
  "comes before": `a + b > b + a`, never `>=`, which breaks the sort's assumptions (and can crash
  it).
- **All zeros.** Sorted best first, the first piece is "0" only when every piece is "0"; then the
  answer is "0". `"".join(...).lstrip("0") or "0"` also works.
- **Ties are real.** "12" and "1212" give "121212" either way. The comparison returns 0, and either
  order is right.

## Complexity

- **Time: O(n log n · L)**, where L ≤ 10 is the most digits in a number: the sort makes
  O(n log n) comparisons, and each one builds and compares two strings of up to 2L characters.
- **Space: O(n · L)** for the digit strings and the result.

## Pitfalls and variations

- **Sorting by value or by plain string order**: see the table above. Interviewers often start by
  asking what's wrong with these, so have `[9, 10]` and `[83, 8]` ready.
- **Building the answer as an integer.** 100 numbers of up to 10 digits make a 1,000-digit number,
  which no 64-bit type holds. Keep it as text from start to finish.
- **Leading zeros** in the output: `[0, 0]` is "0".
- **A key instead of a comparator.** Since the rule compares endless repetitions, sorting by each
  string repeated to 20 characters (twice the longest), largest first, gives the same order:
  `sorted(pieces, key=lambda s: (s * 20)[:20], reverse=True)`. It avoids `cmp_to_key`, but the
  comparator version is the one to explain.
- **The smallest number** from the same pieces: reverse the rule (`a + b < b + a` puts `a` first).
  Leading zeros then matter more: ask whether "0012" is allowed or should be "12".
- **Pairwise rules in other sorts.** Any time "which of two goes first" depends on both items
  together, write the comparison, check it's transitive, and sort: scheduling jobs by
  `weight / duration` is the same argument.
