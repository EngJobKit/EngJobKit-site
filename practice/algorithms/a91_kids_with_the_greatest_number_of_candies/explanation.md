## Understand the problem

Each kid is tested on their own: give that kid all the extra candies, leave everyone else alone,
and ask whether the kid now holds the most (a tie counts). The answer is one boolean per kid.

| `candies` | `extraCandies` | Answer | Why |
|---|---|---|---|
| `[4, 2, 5, 1, 3]` | 2 | `[T, F, T, F, T]` | the top is 5; 4 + 2 and 3 + 2 reach it |
| `[6, 6, 1]` | 4 | `[T, T, F]` | two kids already share the top |
| `[10, 7, 3]` | 3 | `[T, T, F]` | 7 + 3 = 10 is a tie, which counts |
| `[7]` | 1 | `[T]` | one kid always holds the most |

The kid who already holds the most is always `True`, since adding candies can't hurt.

## Brute force: compare every pair of kids

For each kid, add the extras and check that the total beats or ties every kid:

```python
return [all(mine + extraCandies >= other for other in candies) for mine in candies]
```

That's n comparisons for each of n kids: **O(n²)**. The same cost hides in a shorter line:

```python
return [count + extraCandies >= max(candies) for count in candies]  # max() runs n times
```

`max(candies)` looks like one step but scans the whole list, and here it runs once per kid. With
15,000 kids that's 225 million comparisons, over a second in Python. Spotting a function call's
own cost inside a loop is part of
[reading complexity from code](#/algo/learn/complexity/reading-complexity-from-code).

## The key insight: everyone is compared with the same number

"At least as many as every other kid" means "at least as many as the largest count". The extras
go to one kid at a time, so the largest count among the *others* never grows: it's the largest
count in the list (or, for the leader, something smaller, which the leader beats anyway). So find
the maximum once, then make one comparison per kid.

Rearranged, kid `i` qualifies when `candies[i] >= most - extraCandies`. That's a single
threshold: everyone at or above it is `True`. For Example 1 the top is 5 and the extras are 2, so
the bar is 3:

```array
label: candies
values: 4 2 5 1 3
highlight: 2
caption: first pass: the most anyone holds is 5
---
label: candies
values: 4 2 5 1 3
highlight: 0 2 4
dim: 1 3
caption: second pass: the bar is 5 - 2 = 3, and kids 0, 2 and 4 reach it
```

Two passes of n steps each, instead of n passes.

## The solution

```solution
```

It's correct because the only kids that matter to kid `i` are the others, whose counts don't
change, and beating or tying all of them is the same as beating or tying the largest of them.
Comparing against the largest count overall is equivalent: for any kid but the leader it's the
same number, and the leader is `True` either way.

## Complexity

- **Time: O(n).** One pass to find the maximum and one to build the answer.
- **Space: O(1)** besides the output list of n booleans, which the problem asks for.

## Pitfalls and variations

- **`>` instead of `>=`.** A kid who ties for the most counts. In `[10, 7, 3]` with 3 extras, kid
  1 reaches exactly 10 and must be `True`.
- **`max()` inside the loop.** Correct, but O(n²). It's the most common way this Easy becomes slow,
  and a good habit to name out loud: "max is O(n), so I'll hoist it out of the loop."
- **Updating the maximum as you go.** The extras are imagined, one kid at a time. Adding them to
  `candies[i]` in place would change the answers for later kids.
- **Split the extras among several kids** (a follow-up): to make kid `i` the leader while handing
  out as few candies as possible, the question becomes how many candies kid `i` needs, which is
  `max(0, most - candies[i])`. The same single maximum answers it.
- **Many queries with different `extraCandies`:** sort the counts once, then each query is a
  [binary search](#/algo/learn/patterns/binary-search) for the bar `most - extraCandies`, which
  tells you how many kids qualify in O(log n).
- The same "compute the summary once, outside the loop" step turns up in
  [Product of Array Except Self](#/algo/problem/a08_product_of_array_except_self), where the
  summaries are the products to each side.
