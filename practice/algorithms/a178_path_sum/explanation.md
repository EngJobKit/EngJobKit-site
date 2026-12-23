## Understand the problem

A root-to-leaf path starts at the root, goes down one child at a time, and stops at a leaf. A tree
has exactly one such path per leaf, so the question is: does any leaf's path add up to
`targetSum`?

Two details decide most wrong answers, so confirm them out loud:

- **The path must end at a leaf**, a node with no children. In Example 2, 3 + (-2) = 1 hits the
  target at a node that still has children, and that doesn't count.
- **Values can be negative.** A running sum that overshoots the target can come back down
  further along, so there is no point at which you can stop a path early.

```tree
values: 3 9 -2 null null 6 1
highlight: 3 -2
caption: 3 + (-2) = 1, but -2 has children: not a root-to-leaf path
---
values: 3 9 -2 null null 6 1
highlight: 3 -2 6
caption: 3 + (-2) + 6 = 7: a full path, ending at the leaf 6
```

Edge cases: an empty tree has no paths, so the answer is `False` even for a target of 0. A single
node is its own leaf. A node with one child is **not** a leaf: in `[1, 2]` the only path is 1 → 2.

## Brute force

List every root-to-leaf path, add up each one, and compare. Copying each path into its own list
costs O(n · h) time and memory for n nodes and height h (O(n²) for a tall, thin tree), but we
never need the paths themselves, only their sums. And any correct method has to look at every
node in the worst case (when no path matches), so the goal is one O(n) walk that carries the
running sum along.

## The key insight: pass down what's left

Going down an edge, the target for the rest of the path shrinks by the value just passed. So the
question at the root, "is there a path summing to `t`?", becomes the same question at a child
with `t - root.val`:

```
has_path(None, t) = False
has_path(leaf, t) = (leaf.val == t)
has_path(node, t) = has_path(node.left, t - node.val) or has_path(node.right, t - node.val)
```

Information flows **top-down** here, from parent to child as an argument (see
[trees](#/algo/learn/data-structures/trees)), and the check happens only at the leaves. On
Example 1 with `targetSum = 7`, the number shown beside each step is what remains to be found
below that node:

```tree
values: 3 9 -2 null null 6 1
highlight: 3
caption: at 3: 7 - 3 = 4 is still needed below
---
values: 3 9 -2 null null 6 1
highlight: 9
dim: -2 6 1
caption: at 9, a leaf: 4 - 9 = -5, not 0. This path fails
---
values: 3 9 -2 null null 6 1
highlight: -2
dim: 9
caption: at -2: 4 - (-2) = 6 is still needed below
---
values: 3 9 -2 null null 6 1
highlight: 6
dim: 9 1
caption: at 6, a leaf: 6 - 6 = 0. Found it, so 1 is never visited
```

## The solution

```solution
```

Why it is correct, by induction on the tree's size: an empty tree has no paths. A leaf has
exactly one path, itself. Any other node's root-to-leaf paths are the node followed by a
root-to-leaf path of a non-empty subtree, and such a path sums to `t` exactly when the part below
sums to `t - node.val`, which the recursive calls decide.

Why the leaf test is needed and the `None` test alone isn't: if the function returned
`t == 0` on reaching `None`, then in `[1, 2]` with target 1, the root's missing right child would
report a path summing to 1. Only real leaves end paths.

### Without recursion

A stack of `(node, remaining)` pairs does the same walk:

```python
class Solution:
    def hasPathSum(self, root: TreeNode | None, targetSum: int) -> bool:
        stack = [(root, targetSum)] if root else []
        while stack:
            node, remaining = stack.pop()
            remaining -= node.val
            if node.left is None and node.right is None and remaining == 0:
                return True
            for child in (node.right, node.left):
                if child:
                    stack.append((child, remaining))
        return False
```

## Complexity

- **Time: O(n).** Each node is visited at most once, with O(1) work. A match can stop the walk
  early; a miss visits every node.
- **Space: O(h)** for the recursion or the stack, from O(log n) for a balanced tree to O(n) for a
  stick. See [the call stack](#/algo/learn/complexity/the-call-stack).

## Pitfalls and variations

- **Checking at `None` instead of at leaves** (see above).
- **Pruning when the sum passes the target.** It only works when every value is positive. Here
  `[5, 10, None, -8]` with target 7 overshoots to 15 and comes back to 7 at the leaf.
- **`if not root.left and not root.right`** is fine, but `if not root.val` treats a node holding
  0 as missing.
- **Path Sum II: return every matching path.** Keep the current path in one list: append on the
  way down, record a copy at each matching leaf, and pop on the way back up (backtracking). The
  copies make it O(n · h) in the worst case.
- **Path Sum III: count paths that start and end anywhere going down.** Carry the prefix sums of
  the current root-to-node path in a hash map: a path ending here sums to the target when
  `current - target` is one of those prefix sums. That is
  [subarray sums with a hash map](#/algo/learn/patterns/subarray-sums-with-a-hash-map), done
  on a tree. O(n).
- **Paths that bend** (up one side, down the other) with the largest sum are
  [Binary Tree Maximum Path Sum](#/algo/problem/a173_binary_tree_maximum_path_sum), and
  [Sum Root to Leaf Numbers](#/algo/problem/a179_sum_root_to_leaf_numbers) passes a different
  running value down the same walk.
