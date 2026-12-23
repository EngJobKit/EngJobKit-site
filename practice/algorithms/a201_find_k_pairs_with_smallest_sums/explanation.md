## Understand the problem

Every pair is a choice of a position `i` in `nums1` and a position `j` in `nums2`, so there are
`len(nums1) × len(nums2)` pairs, up to 10^10. We want the `k` with the smallest sums, and `k` is
at most 10^4. The answer is a list of values, not positions, and its order doesn't matter.

The picture that unlocks the problem is the **sum grid**: row `i`, column `j` holds
`nums1[i] + nums2[j]`. Both arrays are sorted, so each row increases to the right and each column
increases downward. The smallest sum is always the top-left cell.

```grid
collabels: 1 6
rowlabels: 0 0 5
1 6
1 6
6 11
highlight: 0,0 1,0
caption: Example 2: the two 0s make two separate rows, so the sum 1 appears twice
```

| `nums1` | `nums2` | `k` | An answer | Why |
|---|---|---|---|---|
| `[1, 4, 9]` | `[2, 3, 8]` | 4 | `[1,2] [1,3] [4,2] [4,3]` | sums 3, 4, 6, 7 |
| `[0, 0, 5]` | `[1, 6]` | 3 | `[0,1] [0,1] [0,6]` or `... [5,1]` | three pairs tie at 6 |
| `[1, 1]` | `[1, 1]` | 4 | `[1,1]` four times | every position pair counts |
| `[-3]` | `[-2, 5]` | 2 | `[-3,-2] [-3,5]` | `k` is every pair |

When sums tie at the cut, several answers are right; the tests accept any of them.

## Brute force

Build every pair, sort by sum, keep the first `k`:

```python
def k_smallest_pairs(nums1, nums2, k):
    pairs = [[u, v] for u in nums1 for v in nums2]
    return sorted(pairs, key=sum)[:k]
```

**O(n1·n2 log(n1·n2))** time and O(n1·n2) memory: 10^10 pairs at the limits, which is
impossible. A first improvement: a cell in row `k` or below has `k` cells above it in its column,
all no larger, so some answer never uses it, and the same goes for columns. Only the first `k`
values of each array matter. That is still up to k² = 10^8 pairs. The large tests
reject anything that looks at every pair, even with a size-`k` heap.

## The key insight: merge the sorted rows

Each row of the grid is a sorted list. Taking the `k` smallest cells of the whole grid is
**merging the rows** and stopping after `k` values, the same job as
[Merge k Sorted Lists](#/algo/problem/a42_merge_k_sorted_lists): keep the front of every list in a
min-heap, pop the smallest, and push the next item from the same list. See
[merging k sorted sources](#/algo/learn/patterns/heaps-and-top-k).

- Push the first cell of each row, `(nums1[i] + nums2[0], i, 0)`. Only the first `min(k, n1)` rows
  are needed: row `k` and below can't contribute, because the first cells of rows `0..k-1` are
  already `k` sums no larger than anything there.
- Pop the smallest `(sum, i, j)` and record `[nums1[i], nums2[j]]`.
- Push the next cell of that row, `(i, j + 1)`, if there is one.
- Stop after `k` pops.

The heap holds the frontier between the cells already taken and the rest. Example 1, with the
heap's cells highlighted and the line tracing the cells popped so far:

```grid
collabels: 2 3 8
rowlabels: 1 4 9
3 4 9
6 7 12
11 12 17
highlight: 0,0 1,0 2,0
caption: start: the first cell of each row is in the heap
---
collabels: 2 3 8
rowlabels: 1 4 9
3 4 9
6 7 12
11 12 17
path: 0,0
highlight: 0,1 1,0 2,0
caption: pop 3, the pair [1, 2]; push the next cell of row 0, 4
---
collabels: 2 3 8
rowlabels: 1 4 9
3 4 9
6 7 12
11 12 17
path: 0,0 0,1
highlight: 0,2 1,0 2,0
caption: pop 4, the pair [1, 3]; push 9
---
collabels: 2 3 8
rowlabels: 1 4 9
3 4 9
6 7 12
11 12 17
path: 0,0 0,1 1,0
highlight: 0,2 1,1 2,0
caption: pop 6 from row 1, the pair [4, 2]; push 7
---
collabels: 2 3 8
rowlabels: 1 4 9
3 4 9
6 7 12
11 12 17
path: 0,0 0,1 1,0 1,1
highlight: 0,2 2,0
caption: pop 7, the pair [4, 3]: that's k = 4. 9 and 11 are never needed
```

Only 6 of the 9 cells were ever computed. With 10^5 values in each array and `k = 10`, the heap
touches about 20 cells out of 10^10.

## The solution

```solution
```

Why it works: within each row, cells are pushed in order, and a cell is pushed only after the cell
to its left was popped. So the heap always holds the smallest not-yet-popped cell of every row that
is still in play, and the smallest of those is the smallest remaining cell overall. Popping `k`
times therefore yields the `k` smallest sums, each position pair exactly once.

Things to watch:

- **Tuples `(sum, i, j)`** compare on the sum first and fall back on the positions, which are
  unique, so ties never compare anything else.
- **The answer holds values,** `[nums1[i], nums2[j]]`, not positions.
- **`min(k, len(nums1))` rows.** Seeding all 10^5 rows works but makes the heap, and every
  operation on it, bigger than necessary.
- **Ties.** Equal sums come out in some order; any order is right.

## Another way: start from one corner

Push only `(0, 0)`. Each time you pop `(i, j)`, push both its right neighbour `(i, j + 1)` and its
lower neighbour `(i + 1, j)`. A cell has two neighbours that can push it, so keep a set of cells
already pushed, or the same pair comes out twice. The cost is also O(k log k), with a set to
manage. The row-merge version above avoids the set by only ever moving right.

## Complexity

- **Time: O(k log k).** Seeding is O(min(k, n1)). Each of the `k` pops is followed by at most one
  push, and the heap never holds more than `min(k, n1)` cells, so each operation is O(log k).
- **Space: O(k)** for the heap, plus the `k` pairs returned.

| Approach | Time | Extra space |
|---|---|---|
| Every pair, sorted | O(n1·n2 log(n1·n2)) | O(n1·n2) |
| First `k` of each array, size-k heap | O(k² log k) | O(k) |
| Merge the rows with a heap | O(k log k) | O(k) |

## Pitfalls and variations

- **Assuming the next pair is always `(i + 1, j)` or `(i, j + 1)` of the last one** (two pointers).
  The next smallest sum can be anywhere on the frontier, which is why a heap is needed.
- **The two-neighbour version without a visited set** pushes cell `(1, 1)` twice, once from
  `(0, 1)` and once from `(1, 0)`.
- **Overflow in Java and C++.** Values are up to 10^9 in absolute value, so a sum is at most
  2 × 10^9 in absolute value. That still fits in a 32-bit `int` (the limit is about 2.147 × 10^9),
  but a comparator written as `a[0] - b[0]` on sums can overflow. Use `Integer.compare`.
- **Kth Smallest Element in a Sorted Matrix** is the same frontier search on a given grid. It also
  has a binary-search-on-the-value solution: count how many cells are at most `x`.
- **The k-th smallest sum of choosing one value from each of m sorted rows** generalizes this by
  merging two rows at a time.
- **Unsorted inputs:** sort them first, O(n log n), then proceed.
