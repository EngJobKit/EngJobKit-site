## Understand the problem

Each row is sorted, and each row starts above where the previous one ended. Together these say
something stronger than "every row is sorted": **reading the grid row by row gives one sorted
list**.

```grid
2 4 7 9
11 15 18 21
25 28 33 40
path: 0,0 0,1 0,2 0,3 1,0 1,1 1,2 1,3 2,0 2,1 2,2 2,3
caption: read in this order, the values only go up
```

```array
label: flat
values: 2 4 7 9 11 15 18 21 25 28 33 40
highlight: 4..7
caption: the same 12 values as one sorted list; row 1 is positions 4 to 7
```

So the question is "is `target` in this sorted list?", and the list just happens to be stored in
rows. Cases to say out loud:

- **One row** or **one column**: the grid is already a plain list (Example 3).
- **A target in the gap between rows**: 10 in Example 2 is above the end of row 0 and below the
  start of row 1.
- **Smaller than the first value or larger than the last.**
- **Repeated values within a row** are allowed ("non-decreasing"). They don't change anything:
  we only need to know whether the target is present.
- **Not square**: `m` and `n` differ, which catches mixing them up.

## Brute force

Check every cell, or `any(target in row for row in matrix)`: **O(m · n)** time, O(1) space. A
step up is to scan down the first column to find the only row that could hold the target, then
search that row: O(m + n) as a scan, or O(m + log n) with a binary search of the row.

With at most 100 × 100 = 10,000 cells, even the full scan finishes in about a millisecond, so the
tests can't time the difference. The problem asks for O(log(m · n)), and that is what the
interviewer is checking.

## The key insight: index the flat list without building it

Copying the grid into one list costs O(m · n), which is no better than scanning. We don't need
the copy, only a way to read **position `k`** of the flat list. Each row holds `n` values, so:

- position `k` is in row `k // n` (how many full rows come before it), and
- in column `k % n` (how far into its row it is).

For Example 1 (`n = 4`), position 6 is row `6 // 4 = 1`, column `6 % 4 = 2`: the 18.

Now run an ordinary [binary search](#/algo/learn/patterns/binary-search) over positions
`0 .. m · n - 1`, converting each middle position to a cell. Example 1, target 18:

```grid
2 4 7 9
11 15 18 21
25 28 33 40
highlight: 1,1
caption: lo = 0, hi = 11, mid = 5 is row 1, col 1: 15 < 18, so lo = 6
---
2 4 7 9
11 15 18 21
25 28 33 40
highlight: 2,0
dim: 0,0 0,1 0,2 0,3 1,0 1,1
caption: lo = 6, hi = 11, mid = 8 is row 2, col 0: 25 > 18, so hi = 7
---
2 4 7 9
11 15 18 21
25 28 33 40
highlight: 1,2
dim: 0,0 0,1 0,2 0,3 1,0 1,1 2,0 2,1 2,2 2,3
caption: lo = 6, hi = 7, mid = 6 is row 1, col 2: found 18
```

The ruled-out cells always form a block at the start and a block at the end of the reading
order, even when they cross row boundaries. That is the flat list showing through.

Example 2, target 10, which falls in the gap between rows:

```array
label: flat
values: 2 4 7 9 11 15 18 21 25 28 33 40
pointers: lo=0 mid=5 hi=11
caption: 15 > 10: hi = 4
---
label: flat
values: 2 4 7 9 11 15 18 21 25 28 33 40
pointers: lo=0 mid=2 hi=4
dim: 5..11
caption: 7 < 10: lo = 3
---
label: flat
values: 2 4 7 9 11 15 18 21 25 28 33 40
pointers: lo=3 mid=3 hi=4
dim: 0..2 5..11
caption: 9 < 10: lo = 4
---
label: flat
values: 2 4 7 9 11 15 18 21 25 28 33 40
pointers: lo=4 mid=4 hi=4
dim: 0..3 5..11
caption: 11 > 10: hi = 3. Now lo > hi, so return False
```

## The solution

```solution
```

**Why it's correct.** The two properties make the row-by-row reading order sorted, and
`(k // n, k % n)` visits the cells in exactly that order as `k` goes from 0 to `m · n - 1`. So
this is the [binary search](#/algo/problem/a139_binary_search) of a sorted list, with the same
promise: if the target is present, its position is in `[lo, hi]`. Each step discards only
positions on the wrong side of the target, the range shrinks every step, and an empty range
means the target isn't there.

**Divide by `n`, the row length.** Not by `m`. On a square grid both work, which is why a test
with `m != n` matters: with `matrix = [[1, 2, 3]]`, position 2 divided by `m = 1` gives row 2,
which doesn't exist.

## Another way: two binary searches

Search the first column for the last row whose first value is at most `target`, then search that
row. Each search is a plain sorted-list search, O(log m) + O(log n) = O(log(m · n)), the same
bound. It is more code (and more boundaries: a target below `matrix[0][0]` has no row), but
some people find it easier to explain. Either is a good answer.

```python
rows = [row[0] for row in matrix]  # O(m) to build; index matrix[mid][0] directly to avoid it
r = bisect.bisect_right(rows, target) - 1  # the last row starting at or below target
if r < 0:
    return False
c = bisect.bisect_left(matrix[r], target)
return c < len(matrix[r]) and matrix[r][c] == target
```

## Complexity

- **Time: O(log(m · n)).** One binary search over `m · n` positions: at most 14 steps for
  10,000 cells. Each step is a division, a remainder and one cell read.
- **Space: O(1).** Two indices; the flat list is never built.

## Pitfalls and variations

- **`mid // m` instead of `mid // n`.** See above. Name the variables `rows` and `cols` if `m` and
  `n` are easy to swap.
- **`hi = m * n` with `while lo <= hi`.** Position `m · n` is past the end, and reading it raises
  an `IndexError` when the target is larger than every value. Closed range: `hi = m * n - 1`.
- **Flattening first.** `flat = [x for row in matrix for x in row]` followed by a binary search is
  correct but O(m · n), which undoes the point.
- **In Java or C++**, `m * n` is at most 10,000 here, but on a huge grid it can overflow an int.
- **Follow-up: rows sorted, columns sorted, but rows don't chain** (Search a 2D Matrix II). The
  reading order is no longer sorted, so this trick fails. Start at the top-right corner: if the
  value is larger than `target`, step left (the whole column below is larger too); if smaller,
  step down (the whole row to the left is smaller too). Each step discards a row or a column:
  O(m + n). That staircase also works on this problem, but it is slower than O(log(m · n)).
- **Follow-up: return the position.** Return `divmod(mid, n)` instead of `True`.
- **Follow-up: the k-th smallest value** of a grid like this one is just `matrix[k // n][k % n]`.
  For the row-and-column-sorted version it needs a heap or a binary search on the value.

More binary search on sorted data:
[Search in Rotated Sorted Array](#/algo/problem/a38_search_in_rotated_sorted_array).
