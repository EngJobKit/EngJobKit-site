## Understand the problem

The BST rule is about whole subtrees, not just children: every value anywhere to the left of a
node is smaller than it, and every value anywhere to the right is larger. Example 2 is the
classic trap. Each parent-child pair looks fine (1 < 2 < 7, and 2 < 6 < 9), but 7 sits in the
left subtree of 6:

```tree
values: 6 2 9 1 7
highlight: 2 7
caption: 2 and 7 are in the right order as parent and child
---
values: 6 2 9 1 7
highlight: 6 7
caption: but 7 is in 6's left subtree, and 7 > 6
```

A useful way to see a valid BST: reading it left to right (an in-order walk), the values climb.
Example 1 reads 1, 2, 4, 6, 7, 9, 12.

Edge cases to say out loud: a single node is valid; equal values are invalid wherever they
appear (Example 3); and the values reach the limits of a 32-bit integer, `-2^31` and
`2^31 - 1`, which matters for how "no bound" is written.

## Brute force: check each node against its whole subtrees

Take the definition literally: at every node, find the largest value in the left subtree and the
smallest in the right, and compare.

```python
class Solution:
    def isValidBST(self, root: TreeNode | None) -> bool:
        def values(node):
            if node is None:
                return []
            return values(node.left) + [node.val] + values(node.right)

        if root is None:
            return True
        if root.left and max(values(root.left)) >= root.val:
            return False
        if root.right and min(values(root.right)) <= root.val:
            return False
        return self.isValidBST(root.left) and self.isValidBST(root.right)
```

It is correct, but each node collects its subtrees' values from scratch, so every node is visited
again for each of its ancestors: O(n · h), which is **O(n²)** for a tall tree. A chain of 987
nodes with a perfect BST of 8,191 nodes below it takes about 8.7 million visits.

The tempting shortcut, comparing each node only with its two children, is O(n) but wrong:
Example 2 passes it.

## The key insight: every node inherits an interval

Think about what the ancestors demand of a node. Each time the path from the root goes **left**
at a node with value `v`, everything below must be smaller than `v`: a ceiling. Each time it goes
**right**, everything below must be larger: a floor. Only the tightest ceiling and the tightest
floor matter, so each node has an open interval `(low, high)` that its value must lie inside,
and a child's interval is its parent's with one end replaced by the parent's value:

```mermaid
flowchart TD
  A["6<br/>(-∞, ∞)"]:::good --> B["2<br/>(-∞, 6)"]:::good
  A --> C["9<br/>(6, ∞)"]:::good
  B --> D["1<br/>(-∞, 2)"]:::good
  B --> E["4<br/>(2, 6)"]:::good
  C --> F["7<br/>(6, 9)"]:::good
  C --> G["12<br/>(9, ∞)"]:::good
```

That is Example 1: every value is inside its interval, so it is valid. In Example 2 the node in
4's place holds 7:

```tree
values: 6 2 9 1 7
highlight: 6
caption: 6 is inside (-∞, ∞). Its left child gets (-∞, 6)
---
values: 6 2 9 1 7
highlight: 2
dim: 6 9
caption: 2 is inside (-∞, 6). Its right child gets (2, 6)
---
values: 6 2 9 1 7
highlight: 7
dim: 6 2 9 1
caption: 7 is not inside (2, 6): invalid
```

Checking one interval per node is O(1), so the whole check is a single walk.

## The solution

```solution
```

Why it is correct, in both directions. If the tree is a valid BST, every node's value satisfies
each ancestor's demand, so it lies inside its interval and the check passes. Conversely, if every
value lies inside its interval, take any node `v` and any node `d` in its left subtree: `d`'s
ceiling is `v.val` or something tighter, because ceilings only shrink on the way down, so
`d.val < v.val`. The right side is symmetric, so the tree is a valid BST.

The comparisons are strict (`low < val < high`), which is what rejects equal values. And the
walk stops at the first value out of range: `and` skips the right subtree when the left one
fails.

## Another way: the in-order walk must climb

An in-order walk (left subtree, node, right subtree) visits a BST's values in increasing order,
and a tree whose in-order sequence strictly increases is a BST. So walk in order and compare each
value with the one before it; see
[tree traversals](#/algo/learn/data-structures/tree-traversals). With an explicit stack:

```python
class Solution:
    def isValidBST(self, root: TreeNode | None) -> bool:
        stack, node, previous = [], root, None
        while stack or node:
            while node:  # go as far left as possible, remembering the way back
                stack.append(node)
                node = node.left
            node = stack.pop()
            if previous is not None and node.val <= previous:
                return False
            previous = node.val
            node = node.right
        return True
```

On Example 2 the walk visits 1, 2, 7 and then 6, which is not larger than 7, so it returns
`False`. It is O(n) time and O(h) space too, and handles the extreme values naturally because
`previous` starts as `None` rather than a sentinel number.

## Complexity

- **Time: O(n).** Each node is checked at most once, in O(1), and the walk stops at the first
  violation.
- **Space: O(h)** for the recursion (or the stack in the in-order version): O(log n) for a
  balanced tree, O(n) for a chain.

## Pitfalls and variations

- **Comparing only with the children.** Example 2, and a swap of two values on opposite sides
  of the root, pass every parent-child check.
- **`<=` where `<` is needed**, or the reverse: equal values make the tree invalid.
- **Sentinels that are real values.** Starting with `low = -2^31` and `high = 2^31 - 1` (Java's
  `Integer.MIN_VALUE` and `MAX_VALUE`) and comparing strictly rejects a valid tree that contains
  one of those values. Use infinity or `None` in Python, `long` bounds in Java, `long long` or a
  null pointer in C++. The same goes for the in-order version's `previous`.
- **Collecting the in-order list and then checking it** is fine, O(n), but uses O(n) memory and
  never stops early.
- **Recover a BST in which two values were swapped:** the in-order sequence has one or two
  descents, and the two nodes to swap back are the first element of the first descent and the
  second element of the last one.
- **Largest BST inside a binary tree:** a post-order walk where each subtree reports whether it
  is a BST, its size, and its minimum and maximum, so the parent can decide in O(1).
- The interval idea is a running state carried down the tree, as in
  [Count Good Nodes in Binary Tree](#/algo/problem/a169_count_good_nodes_in_binary_tree). The
  ordering itself is what
  [Lowest Common Ancestor of a BST](#/algo/problem/a167_lowest_common_ancestor_of_a_binary_search_tree)
  and [Kth Smallest Element in a BST](#/algo/problem/a171_kth_smallest_element_in_a_bst) exploit;
  see [binary search trees](#/algo/learn/data-structures/binary-search-trees).
