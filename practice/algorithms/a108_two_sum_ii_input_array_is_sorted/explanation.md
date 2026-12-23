## Understand the problem

This is [Two Sum](#/algo/problem/a01_two_sum) with two changes that decide the solution: the array
is **sorted**, and the extra space must be **O(1)**. The answer is still a pair of positions, but
1-based, smaller first.

- `[1, 3, 4, 7, 9]`, target 11 → `[3, 4]`: `4 + 7`. Note `1 + 9 = 10` and `3 + 9 = 12` just miss.
- `[2, 2, 5]`, target 4 → `[1, 2]`: equal values are fine when they are different elements.
- `[3, 4]`, target 6 → not a valid input: `3 + 3` would use one element twice, and the problem
  promises an answer.
- Negative numbers and a negative target work like any others: `[-4, -1, 0, 5]`, target -5 →
  `[1, 2]`.

The 1-based positions are the classic slip: compute with 0-based indices, and add 1 to both only
when returning.

## Brute force: every pair

```python
for i in range(len(numbers)):
    for j in range(i + 1, len(numbers)):
        if numbers[i] + numbers[j] == target:
            return [i + 1, j + 1]
```

**O(n²) time**, O(1) space. With 30,000 numbers that's 450 million pairs, and when the answer is
the last pair the loop checks all of them. The space rule is met; the time isn't.

## Two answers that ignore part of the problem

**The Two Sum hash map.** Store each value's position and look up `target - x`. It's O(n) time,
but **O(n) space**, which breaks the rule, and it never uses the sorting. When an input is sorted
and the obvious tool doesn't need that, the interviewer expects you to use the order.

**Binary search for each partner.** For each `numbers[i]`, binary-search `target - numbers[i]` in
`numbers[i + 1:]` (by index range, without slicing):

```python
from bisect import bisect_left

for i, x in enumerate(numbers):
    j = bisect_left(numbers, target - x, i + 1)  # search only to the right of i
    if j < len(numbers) and numbers[j] == target - x:
        return [i + 1, j + 1]
```

That's **O(n log n) time and O(1) space**: a correct answer, and a good step to say out loud (see
[binary search](#/algo/learn/patterns/binary-search)). But each search starts from scratch and
learns nothing from the one before.

## The key insight: one comparison rules out a whole element

Look at the smallest and the largest numbers together, `numbers[lo]` and `numbers[hi]`:

- **The sum is too small.** `numbers[lo]` is too small even with the largest partner there is, so
  it is in no pair at all. Move `lo` right.
- **The sum is too big.** By the same argument, `numbers[hi]` is too big even with the smallest
  partner. Move `hi` left.
- **The sum is right.** That's the pair.

Each step discards one element for good, so the pointers meet after at most n - 1 steps. This is
the [two pointers from both ends](#/algo/learn/patterns/two-pointers) walk. On Example 1:

```array
label: numbers
values: 1 3 4 7 9
pointers: lo=0 hi=4
caption: 1 + 9 = 10 < 11: 1 is too small for any partner, lo moves
---
label: numbers
values: 1 3 4 7 9
pointers: lo=1 hi=4
dim: 0
caption: 3 + 9 = 12 > 11: 9 is too big for any partner left, hi moves
---
label: numbers
values: 1 3 4 7 9
pointers: lo=1 hi=3
dim: 0 4
caption: 3 + 7 = 10 < 11: lo moves
---
label: numbers
values: 1 3 4 7 9
pointers: lo=2 hi=3
dim: 0 1 4
highlight: 2 3
caption: 4 + 7 = 11: return [3, 4]
```

### Why the walk can't skip the answer

Picture every pair's sum in a table: row `i`, column `j`, one cell for each `i < j`. Because the
array is sorted, the sums grow from left to right along a row and from top to bottom down a column.
The walk starts in the top-right corner. A sum that's too small is the **largest** in its row, so
the whole row is too small and can go. A sum that's too big is the **smallest** in what's left of
its column, so that column can go.

```grid
collabels: 1 3 4 7 9
rowlabels: 1 3 4 7 9
_ 4 5 8 10
_ _ 7 10 12
_ _ _ 11 13
_ _ _ _ 16
_ _ _ _ _
highlight: 0,4
caption: 10 < 11 and it is the largest sum in its row: the row of 1 goes
---
collabels: 1 3 4 7 9
rowlabels: 1 3 4 7 9
_ 4 5 8 10
_ _ 7 10 12
_ _ _ 11 13
_ _ _ _ 16
_ _ _ _ _
dim: 0,1 0,2 0,3 0,4
highlight: 1,4
caption: 12 > 11 and it is the smallest left in its column: the column of 9 goes
---
collabels: 1 3 4 7 9
rowlabels: 1 3 4 7 9
_ 4 5 8 10
_ _ 7 10 12
_ _ _ 11 13
_ _ _ _ 16
_ _ _ _ _
dim: 0,1 0,2 0,3 0,4 1,2 1,3 1,4 2,4 3,4
path: 0,4 1,4 1,3 2,3
highlight: 2,3
caption: the row of 3 goes too, and the walk lands on 4 + 7 = 11
```

Every discarded row or column holds no cell equal to the target, so the answer's cell is never
thrown away. The walk visits at most one cell per row or column it removes: O(n) cells out of
n²/2.

## The solution

```solution
```

`lo < hi` (not `lo <= hi`) is what keeps an element from pairing with itself. Duplicates need no
special handling: with `[2, 2, 5]` and target 4, the first sum is `2 + 5 = 7`, `hi` moves, and
`2 + 2` is found with `lo` and `hi` on the two different 2s.

## Complexity

- **Time: O(n).** Each step moves `lo` right or `hi` left, and they stop when they meet, so there
  are at most n - 1 steps.
- **Space: O(1).** Two indices. The output is two numbers.

## Pitfalls and variations

- **Returning 0-based indices.** The positions start at 1 here.
- **`while lo <= hi`.** With `lo == hi` the sum is one element counted twice.
- **Moving the wrong pointer.** Too small means move `lo` (to a bigger number); too big means move
  `hi`. Getting it backwards walks away from the answer.
- **Overflow.** Here the sum is at most 2 × 10^5. With values near 2^31, the sum of two `int`s can
  overflow in Java and C++: use `long`, or compare `numbers[lo]` with `target - numbers[hi]`.
- **No answer promised.** Return `[]` (or what the interviewer asks for) when the pointers meet.
- **Every pair with distinct values.** After a match, move both pointers past all copies of their
  values and keep going. That loop is the inside of [3Sum](#/algo/problem/a02_three_sum).
- **The pair whose sum is closest to the target.** The same walk, keeping the best difference
  seen. It's the inner loop of [3Sum Closest](#/algo/problem/a114_three_sum_closest).
- **Count the pairs with a sum below the target.** When `numbers[lo] + numbers[hi] < target`, every
  partner from `lo + 1` to `hi` works too: add `hi - lo` and move `lo`.
- **One number from each of two sorted arrays.** Start one pointer at the front of the first and
  the other at the back of the second: the same argument holds.
- **The input isn't sorted.** Sort `(value, index)` pairs and walk them in O(n log n), or go back to
  the hash map: O(n) time, O(n) space.
