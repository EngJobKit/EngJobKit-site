## Understand the problem

A tree is height-balanced when **every** node passes the test: the heights of its two subtrees
differ by at most one. The root passing is not enough. In Example 2 the root's subtrees both have
height 3, but node 2 has a left subtree of height 2 and an empty right one:

```tree
values: 1 2 3 4 null null 5 6 null null 7
highlight: 1
caption: the root: heights 3 and 3, fine
---
values: 1 2 3 4 null null 5 6 null null 7
highlight: 2
dim: 3 5 7
caption: node 2: heights 2 and 0, so the tree is not balanced
```

Balanced does not mean full. Example 1 has gaps on several levels and is still balanced, because
no single node is lopsided by more than one level.

Edge cases: the empty tree and a single node are balanced, two nodes in a row are balanced
(heights 1 and 0), and three in a row are not (heights 2 and 0 at the top).

## Brute force: check every node from the top

Write `height()`, compare the two sides of the root, and check both children the same way:

```python
class Solution:
    def isBalanced(self, root: TreeNode | None) -> bool:
        def height(node):
            if node is None:
                return 0
            return 1 + max(height(node.left), height(node.right))

        if root is None:
            return True
        if abs(height(root.left) - height(root.right)) > 1:
            return False
        return self.isBalanced(root.left) and self.isBalanced(root.right)
```

It is correct, but each check at a node walks that node's whole subtree, so a node is measured
again for every ancestor that gets checked: O(n · h) for a tree of height h. When the answer is
`True`, every node is checked, and a balanced tree is short: its height is at most about
1.44 log₂ n, so this is O(n log n).

That is only a log factor away from O(n), so this problem has no time-limited test: on 5,000
nodes the gap is about a dozen times the work, a few milliseconds. The interviewer still expects
the one-pass solution below, and "can you do it in O(n)?" is the usual follow-up when you offer
this version first.

## The key insight: heights come up from the bottom, and the check rides along

The brute force asks for heights from the top down, and each answer needs a walk of the whole
subtree. Turn it around: in a
[post-order walk](#/algo/learn/data-structures/tree-traversals), a node is handled after both of
its children, so their heights are already known. One function can return each node's height and
check the node at the same moment.

It needs a way to say "a node down here failed". Heights are never negative, so -1 can carry that
message, and as soon as a child returns -1 the node returns -1 too without looking further:

```mermaid
flowchart TD
  S["height(node)"] --> N{"node is None?"}
  N -- yes --> Z["return 0"]:::good
  N -- no --> L["left = height(node.left)"]
  L --> LB{"left == -1?"}
  LB -- yes --> F["return -1"]:::bad
  LB -- no --> R["right = height(node.right)"]
  R --> RB{"right == -1 or<br/>abs(left - right) > 1?"}
  RB -- yes --> F
  RB -- no --> H["return 1 + max(left, right)"]:::good
```

On Example 2 the walk goes down the left side first:

```tree
values: 1 2 3 4 null null 5 6 null null 7
highlight: 6
dim: 1 2 3 4 5 7
caption: 6 is a leaf: sides 0 and 0, returns height 1
---
values: 1 2 3 4 null null 5 6 null null 7
highlight: 4
dim: 1 2 3 5 7
caption: 4: sides 1 and 0, fine, returns 2
---
values: 1 2 3 4 null null 5 6 null null 7
highlight: 2
dim: 1 3 5 7
caption: 2: sides 2 and 0 differ by 2, returns -1
---
values: 1 2 3 4 null null 5 6 null null 7
highlight: 1
dim: 3 5 7
caption: 1 gets -1 from its left and returns -1: 3, 5 and 7 are never visited
```

## The solution

```solution
```

Why it is correct, by induction on the subtree: the helper returns -1 exactly when some node in
the subtree is lopsided, and the true height otherwise. An empty subtree has no nodes and height
0. For a node, if either child's subtree holds a lopsided node, so does this one; if not, both
values are real heights, the node is lopsided exactly when they differ by more than one, and
otherwise its height is one more than the taller side.

Returning a pair `(balanced, height)` is just as good and reads more plainly in some languages;
the -1 trick packs both into one integer.

## Complexity

- **Time: O(n).** Each node is visited at most once, with O(1) work, and the walk stops at the
  first lopsided node it finishes.
- **Space: O(h)** for the recursion. A balanced tree is O(log n) deep, but the walk can go down a
  tall unbalanced branch before it finds the problem, so O(n) in the worst case.

## Pitfalls and variations

- **Only checking the root.** Example 2 is the counterexample.
- **Letting -1 slip through.** If the helper doesn't test for -1 before comparing, a failed child
  (-1) beside an empty sibling (0) differs by 1 and looks fine, and the failure is lost.
- **Off by one in the test.** The condition is `abs(left - right) <= 1`; `< 1` would demand equal
  heights everywhere.
- **Comparing leaf depths.** "The shallowest and deepest leaves differ by at most one" is a
  different, stricter rule. A balanced tree of height 5 can have a leaf at depth 3: build it with
  a left subtree of height 4 and a right subtree of height 3, each as sparse as balance allows.
- **Why it matters.** A search tree's operations cost O(height), and this is exactly the rule an
  AVL tree keeps after every insert and delete, using rotations, to stay O(log n) deep. See
  [balanced trees](#/algo/learn/data-structures/balanced-trees).
- **Balance a BST:** read its values in order (they come out sorted), then rebuild by making the
  middle value the root and recursing on each half.
- The same return-one-thing, check-another shape solves
  [Diameter of Binary Tree](#/algo/problem/a164_diameter_of_binary_tree), and the height
  recursion on its own is
  [Maximum Depth of Binary Tree](#/algo/problem/a22_maximum_depth_of_binary_tree).
