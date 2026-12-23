## Understand the problem

The input gives the *changes* between checkpoints, and the question is about the altitudes
themselves. The altitude at checkpoint `k` is the sum of the first `k` gains, and checkpoint 0,
at altitude 0, is one of the candidates.

| `gain` | Altitudes | Answer | Why |
|---|---|---|---|
| `[3, -1, 4, -6, 2]` | 0, 3, 2, 6, 0, 2 | 6 | the peak is in the middle |
| `[-2, -3, 1]` | 0, -2, -5, -4 | 0 | never above the start |
| `[1, 1, -5, 2, 3, 1]` | 0, 1, 2, -3, -1, 2, 3 | 3 | the peak is the last checkpoint |
| `[5]` | 0, 5 | 5 | one step |

`n` gains describe `n + 1` checkpoints. Forgetting the starting checkpoint is the classic slip.

## Brute force: recompute each altitude

Each altitude is a sum of a prefix of `gain`, so compute every prefix sum from scratch:

```python
return max([0] + [sum(gain[: i + 1]) for i in range(len(gain))])
```

`sum(gain[: i + 1])` costs i + 1 additions, so all of them together cost 1 + 2 + ... + n:
**O(n²)**. It reads like one line of work, which is why it's worth
[reading the cost of a call inside a loop](#/algo/learn/complexity/reading-complexity-from-code).
For 20,000 gains that's 200 million additions, over a second in Python.

## The key insight: each altitude is the previous one plus one gain

Consecutive prefix sums share everything but the last term: the altitude at `k + 1` is the
altitude at `k` plus `gain[k]`. That's the [prefix sum](#/algo/learn/patterns/prefix-sums-and-products)
recurrence, and since we only need the largest altitude, not all of them, we don't even keep the
array. Two numbers carry the whole past: the current altitude and the highest so far. This is
[running state in one pass](#/algo/learn/patterns/running-state-in-one-pass). Walking Example 1:

```array
label: gain
values: 3 -1 4 -6 2
pointers: i=0
highlight: 0
caption: altitude 0 + 3 = 3. Highest 3
---
label: gain
values: 3 -1 4 -6 2
pointers: i=1
highlight: 1
caption: altitude 3 - 1 = 2. Highest stays 3
---
label: gain
values: 3 -1 4 -6 2
pointers: i=2
highlight: 2
caption: altitude 2 + 4 = 6. Highest 6
---
label: gain
values: 3 -1 4 -6 2
pointers: i=3
highlight: 3
caption: altitude 6 - 6 = 0. Highest stays 6
---
label: gain
values: 3 -1 4 -6 2
pointers: i=4
highlight: 4
caption: altitude 0 + 2 = 2. Highest stays 6: the answer
```

## The solution

```solution
```

Both numbers start at 0: the altitude because the hiker starts at 0, and the best-so-far because
checkpoint 0 counts. That's what makes Example 2 return 0 instead of -2.

## Complexity

- **Time: O(n).** One addition and one comparison per gain.
- **Space: O(1).** Two integers. Building the full list of altitudes would be O(n), and isn't
  needed.

## Pitfalls and variations

- **Starting `highest` at `gain[0]` or at minus infinity.** Then a trail that only goes down
  reports a negative peak, but the start at altitude 0 is higher.
- **Returning the final altitude.** That's the altitude at the end of the trail, not the highest.
- **Recomputing with `sum(gain[:i])`**: correct, but O(n²).
- **The lowest point, or the biggest climb from a low to a later high:** the biggest climb is
  [Best Time to Buy and Sell Stock](#/algo/problem/a03_best_time_to_buy_and_sell_stock) run on the
  altitudes: keep the lowest altitude so far and the best difference.
- **Many questions about the trail** ("how much does the altitude change between checkpoints `a`
  and `b`?"): build the full prefix-sum array once, and each answer is
  `altitude[b] - altitude[a]`, O(1) per question.
- **The minimum starting value that keeps a running total positive** ("Minimum Value to Get
  Positive Step by Step Sum") is the same pass watching the lowest prefix sum instead of the
  highest.
