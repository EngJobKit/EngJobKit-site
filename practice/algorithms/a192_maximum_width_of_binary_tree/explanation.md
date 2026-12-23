## Understand the problem

Picture each level as a row of seats, as many as a complete tree would have there: 1, 2, 4, 8...
A missing node leaves its seat empty, and also every seat its children would have taken below it.
A level's width is the stretch of seats from its leftmost occupied one to its rightmost, empty
seats in between included. Example 3 has only two nodes on each level below the root, but they
drift apart:

```array
label: level 2
values: 2 3
pointers: first=0 last=1
caption: width 2
---
label: level 3
values: 4 _ _ 5
pointers: first=0 last=3
caption: width 4: the two empty seats between 4 and 5 count
---
label: level 4
values: 6 _ _ _ _ _ _ 7
pointers: first=0 last=7
caption: width 8: 6 is the left child of 4, 7 the right child of 5
```

Edge cases: a single node has width 1; a stick, where every node has one child, has width 1 on
every level, however deep; and empty seats *outside* the two ends never count (Example 2).

## Brute force: fill the gaps with placeholders

Run a level-by-level BFS, but keep a `None` placeholder in the level's list for every empty seat
between the ends, and give each placeholder two placeholder children on the next level. Trim the
`None`s at both ends, and the list's length is the width.

It gives the right answer, but each level costs its width, not its number of nodes, and widths
double on every level. Two paths that part at the root and run 22 levels down are 45 nodes, yet
the placeholders add up to about 8 million. Run them 31 levels down, which still fits the
problem's limits (a width of 2^31 − 1), and it's 4 billion. The work has to depend on the nodes
that exist, not on the seats.

## The key insight: number the seats, like a heap

Number the seats on each level from 0 at the left. A node in seat `p` has its children in seats
`2p` and `2p + 1`: the seats to the left of `p` hold `p` nodes' worth of children, two each. It is
the same rule that stores a [heap](#/algo/learn/data-structures/heaps) in an array, applied level
by level. A node's seat can be computed from its parent's alone, so nobody needs to look at the
empty seats.

```mermaid
flowchart TD
  A["1, seat 0"] --> B["2, seat 0"]
  A --> C["3, seat 1"]
  B --> D["4, seat 0"]
  C --> E["5, seat 2·1+1 = 3"]
  D --> F["6, seat 0"]:::good
  E --> G["7, seat 2·3+1 = 7"]:::good
```

Walk the tree level by level ([BFS by levels](#/algo/learn/patterns/bfs-by-levels-and-shortest-paths))
carrying `(node, seat)` pairs. Each level's list is in left-to-right order, so its first and last
pairs are the two ends, and the width is `last - first + 1`.

### Keep the numbers small

Seat numbers double on every level. Python's integers grow as needed, but 1,000 levels down a seat
number has about 300 digits, and in Java or C++ a 64-bit integer overflows after 63 levels. Since
only differences within a level matter, subtract the level's first seat from every seat on it
before computing the children's seats. A level that started at seat 1,000 now starts at 0, and its
children's numbers shift by the same amount, so every difference stays the same. Two branches that
stay side by side for 1,000 levels show the effect:

| Level | Seats, as numbered | Seats, renumbered from 0 |
|---|---|---|
| 2 | 0 and 1 | 0 and 1 |
| 3 | 1 and 2 | 0 and 1 |
| 4 | 3 and 4 | 0 and 1 |
| 1,000 | 2^998 − 1 and 2^998 | 0 and 1 |

After renumbering, every seat number on a level is less than the level's width, so the children's
numbers stay below twice the width, under 2^32.

## The solution

```solution
```

The two-list BFS (`level` and `next_level`) makes the ends of a level easy to read:
`level[0]` and `level[-1]`. Children are added left before right, and the parents are processed
left to right, so each new list is in seat order too.

## DFS works too

A depth-first walk can do the same with one list: `first[d]` is the seat of the leftmost node at
depth `d`, recorded the first time the walk reaches that depth. A pre-order walk (node, left,
right) reaches every depth at its leftmost node first, so each node's width candidate is its seat
minus `first[depth]`, plus one. Renumbering works here too, as long as every node at a depth
subtracts the same `first[depth]`:

```python
class Solution:
    def widthOfBinaryTree(self, root: TreeNode | None) -> int:
        first = []  # first[d]: the leftmost seat at depth d
        best = 0

        def visit(node, depth, seat):
            nonlocal best
            if node is None:
                return
            if depth == len(first):
                first.append(seat)
            seat -= first[depth]  # renumber, so the leftmost seat is 0
            best = max(best, seat + 1)
            visit(node.left, depth + 1, 2 * seat)
            visit(node.right, depth + 1, 2 * seat + 1)

        visit(root, 0, 0)
        return best
```

## Complexity

- **Time: O(n).** Each node is handled once, with O(1) arithmetic on numbers below 2^32. Empty
  seats cost nothing.
- **Space: O(m)**, where m is the largest number of nodes on one level (not the width): the BFS
  holds one level of pairs. The DFS version uses O(h) for the recursion and the `first` list.

## Pitfalls and variations

- **Counting nodes per level.** Example 3 has two nodes on its last level but width 8.
- **Placeholders for empty seats** cost the width of every level, which can be exponential in the
  depth.
- **Overflow.** Without renumbering, seats overflow 64 bits after 63 levels. (Unsigned arithmetic
  that wraps around happens to keep the differences right, since the true width fits, but that is
  harder to explain than renumbering.) An `int` for the renumbered seats isn't enough either:
  `2 * seat + 1` can pass 2^31 while the width doesn't, so use a 64-bit integer.
- **Floating point.** Seats as doubles lose precision: 2^998 − 1 rounds to 2^998, and the width of
  two side-by-side nodes comes out as 1.
- **Check a complete tree** with the same numbering: number the nodes in BFS order (the root 1,
  children `2i` and `2i + 1`). The tree is complete exactly when the largest number equals the
  number of nodes.
- **Vertical order traversal** numbers columns instead: the left child of column `c` is at `c - 1`
  and the right child at `c + 1`, so different nodes can share a column. The BFS carrying a number
  with each node is the same.
- Related: [Binary Tree Level Order Traversal](#/algo/problem/a25_binary_tree_level_order_traversal)
  and [Maximum Level Sum of a Binary Tree](#/algo/problem/a189_maximum_level_sum_of_a_binary_tree)
  use the same level-by-level loop.
