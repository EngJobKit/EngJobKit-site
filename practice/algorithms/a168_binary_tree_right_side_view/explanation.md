## Understand the problem

From the right you see one node per level: the last one when the level is read from left to
right. That is not the same as following right children. In Example 2 the right side ends at 3,
and the nodes seen below it are on the left:

```tree
values: 1 2 3 4 null null null 7
highlight: 1
caption: level 1 is [1]: seen 1
---
values: 1 2 3 4 null null null 7
highlight: 3
dim: 1
caption: level 2 is [2, 3]: seen 3, which hides 2
---
values: 1 2 3 4 null null null 7
highlight: 4
dim: 1 2 3
caption: level 3 is [4]: nothing stands in front of it, so it is seen
---
values: 1 2 3 4 null null null 7
highlight: 7
dim: 1 2 3 4
caption: level 4 is [7]: seen 7
```

So the answer has exactly as many values as the tree has levels. Edge cases: an empty tree gives
`[]`, and in a stick (every node with one child) every node is seen, whichever side it hangs on.

## Brute force: one search per level

Find the height, then for each depth search for the rightmost node at that depth: a depth-first
search that tries right children before left ones and stops at the first node it reaches at that
depth. It is correct, but every search starts again from the root, and a level whose rightmost
node hangs far to the left makes the search cross everything to its right first:

```tree
values: 1 2 3 4 5 6 7 8 null null null null null null null null 9
highlight: 1 3 7 6 2 5 4 8
dim: 9
caption: the search for level 4 visits 1, 3, 7, 6, 2, 5 and 4 before reaching 8
```

The search for level 5 then repeats all of that to reach 9. That is O(n · h) time: **O(n²)** for
a tall tree. A perfect tree of 8,191 nodes with a tail of 987 nodes below its leftmost leaf costs
about 16 million calls this way, against 9,178 node visits below.

## The key insight: a queue hands out the levels in order

Breadth-first search with a queue visits the nodes level by level, and within a level from left
to right, provided each node queues its left child before its right
([BFS by levels](#/algo/learn/patterns/bfs-by-levels-and-shortest-paths)). At the start of each
round the queue holds exactly one level: take out that many nodes, queue their children, and the
last node taken out is the one seen from the right. On Example 2:

```array
label: queue
values: 1
highlight: -1
caption: round 1: one node, and the last is 1
---
label: queue
values: 2 3
highlight: -1
caption: round 2: 1 queued 2 and 3; the last is 3
---
label: queue
values: 4
highlight: -1
caption: round 3: only 2 had a child, so the level is [4]
---
label: queue
values: 7
highlight: -1
caption: round 4: 7, and then the queue is empty
```

The answer is `[1, 3, 4, 7]`. This is
[Binary Tree Level Order Traversal](#/algo/problem/a25_binary_tree_level_order_traversal) keeping
only the last value of each level.

## The solution

```solution
```

Two details make it work. The level's size is read **once**, before the inner loop, because the
queue grows during it; the children queued in this round belong to the next one. And the node
recorded is the one at position `size - 1`, the last of the level, because the left-before-right
queuing order puts the rightmost node last.

## Another way: right-first depth-first search

A depth-first walk can do it too, if it carries the depth and goes **right before left**. Then
the first node it reaches at each depth is the rightmost one at that depth, so record a node
exactly when its depth equals the number of values recorded so far. On Example 2:

| Visit | Depth | New depth? | `seen` afterwards |
|---|---|---|---|
| 1 | 0 | yes | `[1]` |
| 3 | 1 | yes | `[1, 3]` |
| 2 | 1 | no | `[1, 3]` |
| 4 | 2 | yes | `[1, 3, 4]` |
| 7 | 3 | yes | `[1, 3, 4, 7]` |

```python
class Solution:
    def rightSideView(self, root: TreeNode | None) -> list[int]:
        seen = []

        def visit(node, depth):
            if node is None:
                return
            if depth == len(seen):  # the first node reached on this level
                seen.append(node.val)
            visit(node.right, depth + 1)  # right first, so it is reached first
            visit(node.left, depth + 1)

        visit(root, 0)
        return seen
```

Both are O(n). They differ in memory: BFS holds a whole level, DFS one path.

## Complexity

- **Time: O(n).** Each node is queued and taken out once (or visited once by the DFS), with O(1)
  work each time.
- **Space: O(w)** for the queue, where w is the widest level (up to about n/2 in a perfect tree),
  or **O(h)** for the DFS's recursion. The answer itself holds h values.

## Pitfalls and variations

- **Following right children only.** It returns `[1, 3]` for Example 2.
- **Recording the wrong end.** The first node of each level is the left side view. If you queue
  right children before left ones, the first node of each round is the rightmost, and that works
  too, as long as the two choices match.
- **Not fixing the level's size** before the inner loop: the rounds run into each other and the
  levels merge.
- **`list.pop(0)`** shifts the whole list on each call, so a BFS built on it can degrade towards
  O(n²) on wide trees. Use `collections.deque`; see
  [stacks and queues](#/algo/learn/data-structures/stacks-and-queues).
- **Variations on the same loop:** the left side view, the largest value or the average on each
  level, and zigzag order. The **top view** and **bottom view** need a column number per node
  (left child `col - 1`, right child `col + 1`): BFS and keep the first or last node seen in each
  column.
