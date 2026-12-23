## Understand the problem

Among all triples of different positions, find the one whose sum is nearest to `target`, and
return the **sum**, not the triple or the distance. Unlike [3Sum](#/algo/problem/a02_three_sum),
there's always an answer, and there's nothing to deduplicate: we report one number.

In Example 1, `[-3, 5, 1, 8, -6]` with target 4, the ten triples make these sums:

| Sum | -8 | -4 | -1 | 0 | 3 | 3 | 6 | 7 | 10 | 14 |
|---|---|---|---|---|---|---|---|---|---|---|
| Distance from 4 | 12 | 8 | 5 | 4 | **1** | **1** | 2 | 3 | 6 | 10 |

Two triples tie on the sum 3. That's fine: the problem promises one closest **sum**, not one
closest triple. What it rules out is a tie between two different sums, like 3 and 5 here.

Cases to keep in mind:

- **Exactly three numbers**: one triple, and its sum is the answer however far away it is.
- **An exact hit**: the distance is 0 and nothing can beat it, so stop early.
- **The target beyond every sum**: the answer is the sum of the three largest (or smallest)
  numbers.
- **Repeated values** are different elements and can all be used: `[2, 2, 2]` makes 6.

## Brute force: every triple

```python
best = nums[0] + nums[1] + nums[2]
n = len(nums)
for i in range(n):
    for j in range(i + 1, n):
        for k in range(j + 1, n):
            total = nums[i] + nums[j] + nums[k]
            if abs(total - target) < abs(best - target):
                best = total
return best
```

**O(n³)**: about 20 million triples for 500 numbers, seconds in Python. Fixing two numbers and
binary-searching the third in the sorted array gives O(n² log n), a reasonable middle step. But
the same trick as 3Sum gets O(n²).

## The key insight: sort, fix one number, walk a pair inwards

Sort the array. Fix the first number `nums[i]`, and search the numbers after it for the best pair
with two pointers: `lo` at `i + 1`, `hi` at the end. Every total the walk sees is a candidate for
the answer, so check it against the best so far. Then decide which pointer to move:

- **Total below the target.** Every other partner for `nums[lo]` is at a position below `hi`, so
  it's no larger than `nums[hi]`: each of those totals is even further below the target. `nums[lo]`
  can't do better with this `i`, so `lo` moves right.
- **Total above the target.** By the mirror argument, `nums[hi]` can't do better: `hi` moves left.
- **Total equal to the target.** Return it: distance 0 is unbeatable.

This is the 3Sum walk ([two pointers](#/algo/learn/patterns/two-pointers), with the "fixed plus a
pair" shape); only the test at each step differs. The argument for moving is the same, and it
never needs an exact match: each move discards totals that are no closer than the one just
checked.

Example 1 sorted is `[-6, -3, 1, 5, 8]`, target 4:

```array
label: sorted
values: -6 -3 1 5 8
pointers: i=0 lo=1 hi=4
caption: -6 - 3 + 8 = -1, 5 away: best so far. Below 4: lo moves
---
label: sorted
values: -6 -3 1 5 8
pointers: i=0 lo=2 hi=4
highlight: 0 2 4
caption: -6 + 1 + 8 = 3, 1 away: the new best. Below 4: lo moves
---
label: sorted
values: -6 -3 1 5 8
pointers: i=0 lo=3 hi=4
caption: -6 + 5 + 8 = 7, 3 away. Above 4: hi moves, and the pair is done
---
label: sorted
values: -6 -3 1 5 8
pointers: i=1 lo=2 hi=4
dim: 0
caption: -3 + 1 + 8 = 6, 2 away. Above 4: hi moves
---
label: sorted
values: -6 -3 1 5 8
pointers: i=1 lo=2 hi=3
dim: 0
caption: -3 + 1 + 5 = 3, also 1 away, not closer. lo moves; i = 2 only gives 14
```

Six totals checked instead of ten; for 500 numbers it's about 125,000 instead of 20 million.

## The solution

```solution
```

`best` starts as a real sum, the first three numbers, so the very first comparison is meaningful,
and any later total that's strictly closer replaces it. Since the closest sum is unique, `<` versus
`<=` doesn't change the answer.

## Complexity

- **Time: O(n²).** Sorting is O(n log n). For each of the n values of `i`, the pointers together make
  at most n moves.
- **Space: O(n)** for the sorted copy (sorting `nums` in place would make it O(1) extra, but it
  changes the caller's list).

## Pitfalls and variations

- **A sentinel that overflows.** Starting `best` at `Integer.MAX_VALUE` in Java or `INT_MAX` in C++
  and computing `best - target` overflows when `target` is negative. Start from a real sum, or keep
  the best *distance* in a `long`.
- **Returning the distance**, or the triple, instead of the sum.
- **Skipping the exact match.** Without the early return, `total == target` must still move a
  pointer, or the loop never ends.
- **Copying 3Sum's duplicate skipping without thinking.** It's harmless here (a repeated `nums[i]`
  finds the same totals), but it isn't needed for correctness, since nothing is reported twice.
- **Ties between two sums.** The tests rule them out. If the interviewer allows them, ask which to
  return (the smaller sum, say) and compare `(distance, total)` pairs.
- **Two numbers instead of three**: the pair walk alone, O(n) after sorting, as in
  [Two Sum II](#/algo/problem/a108_two_sum_ii_input_array_is_sorted).
- **3Sum Smaller (count the triples with a sum below the target).** When `total < target`, every
  `hi'` from `lo + 1` to `hi` works too: add `hi - lo` and move `lo`.
- **4Sum Closest.** One more outer loop, O(n³). Each extra number adds a loop around the same pair
  walk.
