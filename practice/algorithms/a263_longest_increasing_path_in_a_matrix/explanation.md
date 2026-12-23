## Understand the problem

A path walks between side-by-side cells, always to a strictly larger value, and we want the most
cells on any such path. It can start anywhere and turn in any direction.

| `matrix` | Answer | A longest path |
|---|---|---|
| `[[5, 4, 1], [6, 2, 3], [7, 8, 0]]` | 6 | 1, 4, 5, 6, 7, 8 |
| `[[1, 2], [4, 3]]` | 4 | 1, 2, 3, 4: right, down, left |
| `[[4, 4], [4, 4]]` | 1 | equal values never continue a path |
| `[[7]]` | 1 | one cell |
| `[[9], [7], [5], [3]]` | 4 | upwards: 3, 5, 7, 9 |
| `[[9, 8, 7], [2, 1, 6], [3, 4, 5]]` | 9 | starts at the 1 in the middle and spirals out |

Two observations make this problem easier than it looks. The answer is at least 1, since any
single cell is a path. And a path can never visit a cell twice, because the values strictly
increase along it, so we never need a "visited" set.

## Brute force: search from every cell

From each cell, try every larger neighbour, recursively, and keep the longest result
([depth-first search](#/algo/learn/patterns/depth-first-search)):

```python
STEPS = ((1, 0), (-1, 0), (0, 1), (0, -1))


def walk(r: int, c: int) -> int:  # the longest increasing path starting at (r, c)
    best = 1  # the cell on its own
    for dr, dc in STEPS:
        nr, nc = r + dr, c + dc
        if 0 <= nr < rows and 0 <= nc < cols and matrix[nr][nc] > matrix[r][c]:
            best = max(best, 1 + walk(nr, nc))
    return best


answer = max(walk(r, c) for r in range(rows) for c in range(cols))
```

This is correct, but it explores every increasing path separately. On a slope, where each value
is `row + column`, every cell has two larger neighbours (below and to the right), and the paths
split and meet again everywhere:

```grid
0 1 2 3
1 2 3 4
2 3 4 5
3 4 5 6
path: 0,0 0,1 1,1 1,2 2,2 3,2 3,3
caption: a slope: one of the 20 longest paths from 0; each is found separately
```

From the top-left corner of an `n × n` slope there are `C(2n - 2, n - 1)` increasing paths to the
opposite corner: 20 for 4 × 4, but about 2.3 × 10^58 for 100 × 100. The search never finishes.

## The key insight: a cell's answer doesn't depend on the past

When the search reaches a cell, does the way it got there change what's possible next? No. Every
cell already on the path has a smaller value than the current one, and the rest of the path only
visits larger values, so the earlier cells can never be in the way. The longest path from a cell
is a fixed number, the same however we arrive:

```
longest(cell) = 1 + max(longest(nb) for each neighbour nb with a larger value)   # or 1 if none
```

So the memo key is just the cell
([choosing the memo key](#/algo/learn/dynamic-programming/choosing-the-memo-key)), and there are
only `m × n` of them. Add a memo to the search, in the
[helper plus memo](#/algo/learn/dynamic-programming/top-down-helper-plus-memo) shape:

```python
class Solution:
    def longestIncreasingPath(self, matrix: list[list[int]]) -> int:
        rows, cols = len(matrix), len(matrix[0])
        memo = [[0] * cols for _ in range(rows)]  # 0 = not computed yet

        def walk(r: int, c: int) -> int:
            if memo[r][c] == 0:
                best = 1
                for nr, nc in ((r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1)):
                    if 0 <= nr < rows and 0 <= nc < cols and matrix[nr][nc] > matrix[r][c]:
                        best = max(best, 1 + walk(nr, nc))
                memo[r][c] = best
            return memo[r][c]

        return max(walk(r, c) for r in range(rows) for c in range(cols))
```

Each cell is solved once and looks at four neighbours: **O(m × n)** time. This is the answer most
interviewers expect.

> **Key idea.** The memo is safe only because the uphill steps can't form a cycle. In a general
> graph, "the longest simple path from here" depends on which nodes are already used, and no
> small memo key exists (the problem is NP-hard). Strictly increasing values rule cycles out.

## The catch: recursion depth

The memoized search recurses as deep as the path it's following. In a matrix whose values snake
back and forth through every row, the longest path visits every cell: 40,000 calls deep for a
200 × 200 matrix. Python's default limit is 1,000 calls (raise it with `sys.setrecursionlimit`),
and in the browser Java and C++ stop after a few thousand. The tests keep the longest path to 900
cells so a recursive solution passes, but the reference avoids recursion altogether.

## Bottom-up: visit the cells from the largest value down

`longest(cell)` needs only the neighbours with **larger** values. So if we handle the cells in
decreasing order of value, every neighbour a cell needs is already final when we reach it.
Sorting the cells by value gives such an order: it is a
[topological order](#/algo/learn/patterns/topological-sort-and-cycles) of the uphill steps. For
Example 1, the table of `longest` fills like this:

```grid
5 4 1
6 2 3
7 8 0
caption: the matrix
---
_ _ _
3 _ _
2 1 _
highlight: 1,0 2,0 2,1
caption: 8, 7, 6 first: 8 has no larger neighbour; 7 steps to 8; 6 steps to 7
---
4 5 _
3 _ 1
2 1 _
highlight: 0,0 0,1 1,2
caption: then 5 (to 6), 4 (to 5), and 3, whose neighbours are all smaller
---
4 5 6
3 6 1
2 1 2
highlight: 0,2 1,1
caption: 2 and 1 both step to 4 (5 + 1 = 6); 0 steps to 3 or 8: the answer is 6
```

## The solution

```solution
```

Cells with equal values never depend on each other (a step needs a strictly larger value), so
the order among ties doesn't matter.

## Another order: peel off the peaks

Instead of sorting, run [Kahn's algorithm](#/algo/learn/patterns/kahns-algorithm) on the uphill
steps backwards. Count each cell's larger neighbours. The cells with none are peaks: layer 1.
Remove them, which lowers their smaller neighbours' counts, and the cells that reach 0 form layer
2, and so on. The number of layers is the length of the longest path, because a cell in layer `k`
starts a path of exactly `k` cells. This is O(m × n) with no sort, at the cost of a little more
code.

```python
from collections import deque


def longest_by_layers(matrix: list[list[int]]) -> int:
    rows, cols = len(matrix), len(matrix[0])

    def neighbours(r: int, c: int):
        for nr, nc in ((r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1)):
            if 0 <= nr < rows and 0 <= nc < cols:
                yield nr, nc

    higher = [[0] * cols for _ in range(rows)]  # how many larger neighbours each cell has
    for r in range(rows):
        for c in range(cols):
            higher[r][c] = sum(1 for nr, nc in neighbours(r, c) if matrix[nr][nc] > matrix[r][c])
    layer = deque((r, c) for r in range(rows) for c in range(cols) if higher[r][c] == 0)
    layers = 0
    while layer:
        layers += 1
        for _ in range(len(layer)):  # remove this whole layer
            r, c = layer.popleft()
            for nr, nc in neighbours(r, c):
                if matrix[nr][nc] < matrix[r][c]:
                    higher[nr][nc] -= 1
                    if higher[nr][nc] == 0:
                        layer.append((nr, nc))
    return layers
```

## Complexity

- **Time: O(m × n × log(m × n))** for the sort, then O(1) work per cell (four neighbours). The
  memoized search and the layer peeling are O(m × n).
- **Space: O(m × n)** for the table and the sorted cells. The memoized search also uses up to
  O(m × n) of call stack.

## Pitfalls and variations

- **A visited set** isn't needed, and a memo keyed on "cell plus visited set" would defeat the
  point. Strictness already prevents revisits.
- **`>=` instead of `>`.** With equal neighbours allowed, plateaus of equal values form cycles:
  the memoized search recurses forever (or returns wrong answers), and the problem becomes much
  harder.
- **Starting only at the smallest value**, or only at a corner. The longest path can start
  anywhere: take the maximum over all cells.
- **Return the path itself**: remember, for each cell, which neighbour gave its best, then follow
  those links from the best starting cell.
- **Count the increasing paths** instead: the same order, with `count(cell) = 1 + sum(count(nb))`
  over the larger neighbours, usually modulo 1,000,000,007.
- **Diagonal moves allowed**: eight neighbours instead of four; nothing else changes.
- **Any DAG**: the longest path in a directed acyclic graph is the same DP in topological order.
  Here the values hand us that order for free.
- **Related**: [Pacific Atlantic Water Flow](#/algo/problem/a21_pacific_atlantic_water_flow)
  also walks a height grid by comparing neighbours, but searches for reachability rather than
  length.
