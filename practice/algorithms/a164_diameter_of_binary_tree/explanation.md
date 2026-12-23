## Understand the problem

A path is a chain of nodes, each linked to the next, with no node used twice. Its length is the
number of edges, one less than its number of nodes. Every path has exactly one **highest node**,
the one closest to the root: the path climbs up to it from one end and goes down from it to the
other end. One of the two halves can be empty, when the path runs straight down.

That highest node does not have to be the root. In Example 2, the best path through the root has
three edges, but the best path turning at node 2 has four:

```tree
values: 1 2 null 3 4 5 null null 6
highlight: 1 2 3 5
caption: through the root: 1 → 2 → 3 → 5, three edges
---
values: 1 2 null 3 4 5 null null 6
highlight: 5 3 2 4 6
dim: 1
caption: turning at 2: 5 → 3 → 2 → 4 → 6, four edges
```

Edge cases to say out loud: a single node has diameter 0, a stick (every node with one child) of
n nodes has diameter n - 1, and the answer may sit entirely inside one subtree. Ask whether the
length counts edges or nodes; here it is edges.

## Brute force

Try every node `v` as the highest node. The longest path turning at `v` goes as deep as possible
into each subtree, so its length is the height of the left subtree plus the height of the right
subtree, where the height counts nodes (a subtree of height h has its deepest node h edges below
`v`). A separate recursive `height()` gives those numbers:

```python
class Solution:
    def diameterOfBinaryTree(self, root: TreeNode | None) -> int:
        def height(node):
            if node is None:
                return 0
            return 1 + max(height(node.left), height(node.right))

        def best(node):
            if node is None:
                return 0
            through = height(node.left) + height(node.right)
            return max(through, best(node.left), best(node.right))

        return best(root)
```

It is correct, but `height(v)` walks all of `v`'s subtree, so every node is walked again for each
of its ancestors. The total is the sum of all the depths: O(n log n) for a balanced tree, and
**O(n²)** for a tall one. On a stick of 987 nodes with a perfect tree of 8,191 nodes hanging below
it, that is about 8.7 million visits instead of 9,178.

## The key insight: return the height, record the path

The brute force computes the same heights over and over, and they all come from one
[post-order walk](#/algo/learn/data-structures/tree-traversals): a node's height needs its
children's heights, and so does the longest path turning at that node. So one function can do
both jobs. It **returns** the height of its subtree, which is what the parent needs, and on the
way it **records** `left + right` in a running best, which is what the answer needs.

```mermaid
flowchart TD
  P["parent receives 1 + max(L, R)<br/>only one side can continue up"]:::accent
  V["node v<br/>best = max(best, L + R)"]:::good
  P --- V
  V --- A["left subtree<br/>height L"]
  V --- B["right subtree<br/>height R"]
```

On Example 2, the walk finishes the nodes in the order 5, 3, 6, 4, 2, 1:

```tree
values: 1 2 null 3 4 5 null null 6
highlight: 5 3
dim: 1 2 4 6
caption: 5 is a leaf and returns 1. At 3: L = 1, R = 0, best = 1, returns 2
---
values: 1 2 null 3 4 5 null null 6
highlight: 6 4
dim: 1 2 3 5
caption: 6 returns 1. At 4: L = 0, R = 1, best stays 1, returns 2
---
values: 1 2 null 3 4 5 null null 6
highlight: 2
dim: 1
caption: at 2: L = 2, R = 2, best = 4, returns 3
---
values: 1 2 null 3 4 5 null null 6
highlight: 1
caption: at 1: L = 3, R = 0, and 3 < 4, so best stays 4
```

| Node | L | R | L + R | best afterwards | returns |
|---|---|---|---|---|---|
| 5 | 0 | 0 | 0 | 0 | 1 |
| 3 | 1 | 0 | 1 | 1 | 2 |
| 6 | 0 | 0 | 0 | 1 | 1 |
| 4 | 0 | 1 | 1 | 1 | 2 |
| 2 | 2 | 2 | 4 | 4 | 3 |
| 1 | 3 | 0 | 3 | 4 | 4 |

The answer is `best`, 4 edges. The root also returns 4, the height of the whole tree in nodes,
but that is a coincidence: in Example 1 the height is 3 and the diameter 4.

## The solution

```solution
```

Why it is correct: every path has one highest node `v`, and its two halves lie in `v`'s left and
right subtrees, so it has at most L + R edges, and the path down to the deepest node on each side
has exactly that many. The walk evaluates L + R at every node, so the largest value it records is
the diameter.

What to watch for: in Python, `best = ...` inside the nested function makes `best` a new local
variable unless it is declared `nonlocal`, and the first `max(best, ...)` then raises
`UnboundLocalError`. Storing it as `self.best` works too, as long as it is reset at the start of
every call.

## Complexity

- **Time: O(n).** Each node is visited once, with O(1) work per visit.
- **Space: O(h)** for the recursion, where h is the height: O(log n) for a balanced tree and O(n)
  for a stick. See [recursion](#/algo/learn/complexity/recursion).

## Pitfalls and variations

- **Only looking at the root.** `height(root.left) + height(root.right)` gives 3 on Example 2,
  where the answer is 4.
- **Nodes instead of edges.** Counting the nodes on the path is off by one: 5 for Example 1.
- **Returning the wrong value.** The helper must return the height, not the best path: a parent
  can extend only one side of a child's path, never both.
- **Deep trees.** CPython's default recursion limit is about 1,000 calls, so on a 1,000-level tree
  the recursive version needs `sys.setrecursionlimit` (this app's runner raises the limit). An
  iterative version works out the heights bottom-up, for example by visiting the nodes in
  reverse level order so that children come before their parents.
- **Binary Tree Maximum Path Sum** is the same walk with node values instead of edge counts: a
  negative subtree is better left out, so the path through `v` is
  `v.val + max(L, 0) + max(R, 0)` and the helper returns `v.val + max(L, R, 0)`.
- **Longest Univalue Path** counts a side only when the child holds the same value as `v`.
- **A general tree** (any number of children): keep the two largest child heights. For a tree
  given as a graph, two breadth-first searches also work: the farthest node from any start is an
  end of a longest path, and the farthest node from that end gives its length.
- The same return-one-thing, record-another shape solves
  [Balanced Binary Tree](#/algo/problem/a165_balanced_binary_tree), and the height recursion is
  [Maximum Depth of Binary Tree](#/algo/problem/a22_maximum_depth_of_binary_tree).
