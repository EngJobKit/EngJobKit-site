## Understand the problem

A path is a chain of nodes joined by parent-child edges. Because a tree has no cycles, there is
exactly one path between any two nodes, so "a path" really means "a pair of end nodes" (possibly
the same node twice, for a one-node path). Walk it from one end to the other and it climbs
toward the root, reaches a highest node, then descends. So a path has one of three shapes:

- a single node,
- a straight line down from its highest node,
- an upside-down V: up one side of its highest node and down the other.

What it can't do is fork. A path's highest node can use both of its children, but every other
node on it has at most two neighbours on the path: the one it came from and the one it goes to.

```tree
values: 4 2 7 null null -3 5
highlight: 2 4 7 5
caption: a path bends at most once, at its highest node: 2, 4, 7, 5
---
values: 4 2 7 null null -3 5
highlight: 4 7 -3 5
caption: not a path: 7 would join three of its nodes (4, -3 and 5)
```

Edge cases worth naming before coding:

- **All values negative** (Example 3). The path must have at least one node, so the answer is
  the largest single value, not 0.
- **The best path avoids the root** (Example 2), or avoids a negative child but would gladly
  cross a negative node to reach a big positive one below it: in `[5, -2, None, 20]` the best
  path is 20 → -2 → 5 = 23.
- A single node, and long sticks where the best path runs straight down.

## Brute force

Since a path is a pair of end nodes, we could try every pair and add up the path between them:
O(n²) pairs and up to O(h) nodes on each path, where h is the height. That is far too slow.

The shapes above suggest something better: try every node as the **highest** node. For a fixed
top `x`, the best path goes down the left subtree as profitably as possible, down the right
subtree likewise, and skips a side whose best is negative. So we need, for each child, the best
sum of a path that starts there and only goes down:

```python
def down(node):
    """The best sum of a downward path starting at node (0 for no node)."""
    if node is None:
        return 0
    return node.val + max(0, down(node.left), down(node.right))


def max_path_sum(root):
    best, stack = root.val, [root]
    while stack:
        top = stack.pop()
        left = max(0, down(top.left))
        right = max(0, down(top.right))
        best = max(best, top.val + left + right)
        stack.extend(c for c in (top.left, top.right) if c)
    return best
```

This is correct, but `down()` walks each node's whole subtree again, so a node is visited once
for every ancestor: O(n · h). On a stick that is O(n²); on the large test here (a chain of 985
nodes above 10,000 more) it is about 10 million visits, where one pass needs 11,000.

## The key insight: one post-order pass that answers two questions

`down(x)` depends only on `down(x.left)` and `down(x.right)`. So instead of recomputing it, compute
it once per node, bottom-up, children before parents: a post-order walk (see
[tree traversals](#/algo/learn/data-structures/tree-traversals)). Call it `gain`:

```
gain(None) = 0
gain(x)    = x.val + max(0, gain(x.left), gain(x.right))
```

While we are at `x`, with both children's gains in hand, we can also score the best path whose
highest node is `x`, and keep the best score seen in a running maximum:

```
best = max(best, x.val + max(0, gain(x.left)) + max(0, gain(x.right)))
```

The two lines differ in one place, and it is the heart of the problem. The **score** may use both
children, because `x` is the top of that path and the path can bend there. The **returned gain**
uses at most one child, because the parent will extend it upward, and a path that came up through
`x` can't also go down both of `x`'s sides.

On Example 2, `[-5, 6, -2, 3, 8]`, each node reports to its parent:

```tree
values: -5 6 -2 3 8
highlight: 3 8
dim: -5 6 -2
caption: leaves first: 3 and 8 score themselves and return 3 and 8
---
values: -5 6 -2 3 8
highlight: 6 3 8
dim: -5 -2
caption: 6 scores 3 + 6 + 8 = 17 (best so far) and returns 6 + 8 = 14
---
values: -5 6 -2 3 8
highlight: -2
dim: -5 6 3 8
caption: -2 scores -2 and returns -2: its parent will count it as 0
---
values: -5 6 -2 3 8
highlight: -5 6 8
dim: -2 3
caption: -5 scores 14 - 5 + 0 = 9, less than 17. The answer is 17
```

| Node | Left gain, at least 0 | Right gain, at least 0 | Score: path bending here | Returns |
|---|---|---|---|---|
| 3 | 0 | 0 | 3 | 3 |
| 8 | 0 | 0 | 8 | 8 |
| 6 | 3 | 8 | **17** | 6 + max(3, 8) = 14 |
| -2 | 0 | 0 | -2 | -2 |
| -5 | 14 | 0 | 9 | -5 + 14 = 9 |

This is dynamic programming on a tree: each subtree's best downward sum is a subproblem, solved
once and reused by its parent (see [when to use DP](#/algo/learn/dynamic-programming/when-to-use-dp)).
The answer, though, is not the root's value: it is the maximum over all nodes, carried along as
[running state](#/algo/learn/patterns/running-state-in-one-pass).

## The solution

```solution
```

Why it is correct. First, `gain(x)` is the best downward sum from `x`, by induction from the
leaves: a downward path from `x` is `x` alone or `x` followed by a downward path from one child,
and the best of those is `x.val` plus the best child gain if that is positive. Second, every path
has exactly one highest node `x`, and is `x` plus a downward path into each of zero, one or two
of its subtrees; the best such path is `x.val` plus the positive child gains, which is exactly
the score at `x`. The answer is the best path over all possible highest nodes, and the walk
scores every node.

What to watch for:

- **Start `best` at a real path**, the root's value (or negative infinity), never 0, or Example
  3 answers 0, a sum no path has.
- **Clip each child's gain at 0, not the node's own value.** A node on the path always counts,
  even when negative; only a whole branch can be dropped.
- **Return one side, score both.** Returning `val + left + right` lets the parent extend a path
  that already forks.

## Complexity

- **Time: O(n).** Each node is visited once and does O(1) work: two comparisons and an update.
- **Space: O(h)** for the recursion, the height of the tree: O(log n) when balanced, O(n) for a
  stick. Nothing else is stored. The tests stop at 1,000 levels; for deeper trees, run the same
  computation with an explicit stack in post-order, keeping each node's gain in a dictionary
  until its parent reads it.

## Pitfalls and variations

- **A field that isn't reset.** In Java or C++, a `static` or class-level `best` keeps its value
  from the previous call. Set it at the start of each call.
- **Overflow.** Here the sum fits easily in 32 bits (30,000 × 1,000). If the limits grow, use a
  64-bit type.
- **Diameter of Binary Tree** is the same walk with every node worth 1 and no negatives: the
  longest path counts edges, so each node scores `left_depth + right_depth` and returns
  `1 + max(left_depth, right_depth)`. Longest Univalue Path is the same again, counting a side
  only when the child has the same value.
- **Both ends must be leaves.** You can no longer drop a negative branch, and a node with one
  child can't bend (its missing side is not a leaf). Score only nodes with two children, and
  return `val + max(left, right)` over the children that exist.
- **Return the path, not the sum.** Remember which children each node used and the node where
  the best score happened, then walk down from it.
- **A tree with many children per node.** The best bend uses the two largest positive child
  gains, so keep the top two while scanning the children.
- Related walks: [Maximum Depth of Binary Tree](#/algo/problem/a22_maximum_depth_of_binary_tree)
  uses the same post-order shape, and [Path Sum](#/algo/problem/a178_path_sum) covers the
  simpler case where every path runs from the root down to a leaf.
