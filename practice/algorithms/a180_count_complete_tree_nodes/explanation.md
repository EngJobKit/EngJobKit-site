## Understand the problem

Counting the nodes of any binary tree is a plain walk. The point of this problem is the word
**complete**: every level is full except the last, and the last fills from the left with no gaps.
That makes the shape almost entirely fixed by n, so we shouldn't have to look at every node.

```tree
values: 5 8 2 7 1 4 9 3
highlight: 3
caption: Example 1: three full levels (7 nodes) and 1 node on the last level
```

Two facts follow from the definition:

- A **perfect** tree (every level full) with h levels has 1 + 2 + 4 + ... + 2^(h-1) = 2^h - 1
  nodes, so its size needs only h.
- In a complete tree the **leftmost path** from the root is the longest one, and the **rightmost
  path** is the shortest. They have the same length exactly when the last level is full.

Edge cases: the empty tree (0), a single node (1), a perfect tree, and a last level holding just
one node, where the leftmost path is one longer than every other path.

## Brute force: count every node

The walk from the [trees foundations page](#/algo/learn/data-structures/trees) answers it:

```python
class Solution:
    def countNodes(self, root: TreeNode | None) -> int:
        if root is None:
            return 0
        return 1 + self.countNodes(root.left) + self.countNodes(root.right)
```

It is O(n) time and O(log n) space (a complete tree is about log₂ n levels tall). It is correct for
any tree, which is exactly why it is not the answer: it ignores the one thing the problem tells
you about the shape.

## The key insight: one subtree is always perfect

Walk the leftmost and rightmost paths from a node. If they have the same length h, the subtree is
perfect and holds 2^h - 1 nodes: done, without visiting the rest. If they differ, the last level
ends somewhere in the middle, and we split the problem at the root: count each subtree and add 1.

The split is cheap because **at least one of the two subtrees is perfect**. The end of the last
level falls either in the left subtree (then the right subtree's last level is empty, and the
right subtree is perfect, one level shorter) or in the right subtree (then the left subtree's last
level is full, and the left subtree is perfect). So one of the two calls stops after walking its
two paths, and only the other goes deeper.

Here it is on Example 1, where the last level ends at its far left, so the deep branch runs down
the left side:

```tree
values: 5 8 2 7 1 4 9 3
highlight: 5 8 7 3 2 9
caption: at 5: the left path has 4 nodes, the right path 3. Not perfect: split
---
values: 5 8 2 7 1 4 9 3
highlight: 2 4 9
dim: 5 8 7 1 3
caption: at 2: both paths have 2 nodes. Perfect: 2^2 - 1 = 3 nodes
---
values: 5 8 2 7 1 4 9 3
highlight: 8 7 3 1
dim: 5 2 4 9
caption: at 8: paths of 3 and 2 nodes. Not perfect: split again
---
values: 5 8 2 7 1 4 9 3
highlight: 1
dim: 5 2 4 9 8
caption: at 1: a single node is perfect: 1. The split continues only at 7
```

At 7 the paths have 2 and 1 nodes, so it splits once more: 3 is a perfect tree of 1 node, and the
missing right child counts 0. The answers then add up on the way back:

```mermaid
flowchart TD
  A["count(5)<br/>1 + 4 + 3 = 8"]:::accent --> B["count(8)<br/>1 + 2 + 1 = 4"]
  A --> C["count(2)<br/>perfect: 3"]:::good
  B --> D["count(7)<br/>1 + 1 + 0 = 2"]
  B --> E["count(1)<br/>perfect: 1"]:::good
  D --> F["count(3)<br/>perfect: 1"]:::good
  D --> G["None: 0"]:::muted
```

Every call either finishes at once (green) or splits into one call that finishes at once and one
that goes a level deeper. This is [divide and conquer](#/algo/learn/complexity/divide-and-conquer)
where one half of every split is free.

## The solution

```solution
```

Why it is correct: if the two paths match, the last level is full, so the formula is exact.
Otherwise every node is either the root or in one of the two subtrees, both of which are complete
trees, so the two recursive calls count them correctly (by induction on the size of the tree).

What to watch for:

- **Count nodes, not edges, on the paths.** A single node has height 1 here, and `(1 << 1) - 1`
  is 1. Counting edges gives `2^0 - 1 = 0`.
- **Use `1 << h` or `2 ** h`,** not `2 ^ h`, which is XOR in Python, Java and C++.
- **The check must look at both paths.** The leftmost path alone gives the number of levels but not
  how full the last one is.

## Another way: binary search on the last level

All levels above the last are full, so the count is `2^d - 1 + k`, where d is the number of edges
on the leftmost path and k is the number of nodes on the last level. Number the last level's places
0 to `2^d - 1` from the left. They are filled from the left, so "does place i exist?" is true up to
some point and false after it: a [binary search](#/algo/learn/patterns/binary-search) finds the
last true one. To test place i, walk down from the root, reading the d bits of i from the highest:
0 means go left, 1 means go right. On Example 3 (d = 3, places 0 to 7):

```array
label: last level
values: 1 12 7 16 4 _ _ _
pointers: lo=0 hi=7
caption: Example 3: the last existing place is somewhere in 0..7
---
label: last level
values: 1 12 7 16 4 _ _ _
pointers: lo=0 mid=4 hi=7
highlight: 4
caption: place 4 = 100 in binary: right, left, left. It exists, so lo = 4
---
label: last level
values: 1 12 7 16 4 _ _ _
pointers: lo=4 mid=6 hi=7
dim: 6
caption: place 6 = 110: right, right, left. Missing, so hi = 5
---
label: last level
values: 1 12 7 16 4 _ _ _
pointers: lo=4 mid=5 hi=5
dim: 5
caption: place 5 = 101: missing, so hi = 4. Places 0..4 exist: 7 + 5 = 12
```

Each test walks d levels and the search makes about d tests, so this is O(log² n) too, with no
recursion. It has more places for an off-by-one, though: place 0 always exists, so search for the
last existing place with `lo = mid` when it exists, which needs `mid = (lo + hi + 1) // 2` (rounding
down would loop forever on `lo = mid`). The two-paths version is the one most people write
correctly in an interview.

## Complexity

- **Time: O(log² n).** The tree is h = O(log n) levels tall. Each call walks two paths of at most
  h nodes, and only one call per level goes deeper (the other returns at once), so there are
  O(h) calls doing O(h) work each. For 50,000 nodes (16 levels) that is about 32 calls of at most
  32 steps each: around a thousand steps instead of 50,000.
- **Space: O(log n)** for the recursion, one frame per level of the deep branch.

> **Interview tip.** The tests here check correctness only. A test has to list every node of its
> tree, so it can't hold more than about 50,000, and counting 50,000 nodes one by one takes only a
> couple of milliseconds: no time limit can tell O(n) and O(log² n) apart reliably. In an
> interview, though, the O(n) walk usually counts as not having solved the problem. Mention it
> first as the baseline, then use the shape.

## Pitfalls and variations

- **The trick needs a complete tree.** On an arbitrary tree, equal outer paths prove nothing:

```tree
values: 1 2 3 4 null null 5
caption: both outer paths have 3 nodes, but there are 5 nodes, not 7
```

- **`if not node.val`** treats a node whose value is 0 as missing. Test `node is None`.
- **A loop instead of recursion:** compare the leftmost paths of the two subtrees. If they are
  equal (height h), the left subtree is perfect: add `2^h` for it and the root, and move right.
  Otherwise the right subtree is perfect, one level shorter: add `2^(h-1)` and move left.
- **Heaps** store a complete tree in an array, with node i's children at `2i + 1` and `2i + 2`,
  because a complete tree has no gaps. Walking to a place by its bits is the same arithmetic; see
  [heaps](#/algo/learn/data-structures/heaps).
- **Related:** checking that a tree is complete (BFS, and no node may follow the first missing
  child), and [Maximum Depth of Binary Tree](#/algo/problem/a22_maximum_depth_of_binary_tree),
  where the height takes a full walk because the shape is unknown.
