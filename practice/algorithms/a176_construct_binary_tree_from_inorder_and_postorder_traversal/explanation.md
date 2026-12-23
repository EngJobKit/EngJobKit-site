## Understand the problem

The two traversals carry different information:

- **Post-order** visits a node after everything below it, so `postorder[-1]` is the root, and
  every subtree's values appear together, with that subtree's root last.
- **In-order** visits the left subtree, then the node, then the right subtree. Once you know a
  subtree's root, its position in `inorder` splits the subtree's values into left and right.

On Example 1, the root is 8, at position 4 of `inorder`: four values on its left (1, 3, 4, 6)
and two on its right (10, 14). `postorder` lists the left subtree's four values first, then the
right subtree's two, then the root:

```array
label: postorder
values: 1 4 6 3 14 10 8
highlight: 6
caption: the last value is the root: 8
---
label: inorder
values: 1 3 4 6 8 10 14
highlight: 4
caption: 8 is at position 4: four values on its left, two on its right
---
label: postorder
values: 1 4 6 3 14 10 8
highlight: 0..3
dim: 6
caption: so the first 4 values are the left subtree's post-order
```

Each part is the same problem: `inorder = [1, 3, 4, 6]` with `postorder = [1, 4, 6, 3]` gives 3
with children 1 and 6 (and 4 below 6), and `[10, 14]` with `[14, 10]` gives 10 with a right
child 14.

Edge cases: empty lists are the empty tree; a root first in `inorder` has only a right subtree
(Example 2), and a root last in `inorder` only a left one. The values must be distinct, or a
value's position in `inorder` is ambiguous.

## Brute force: search and slice

Written literally, each call finds its root in `inorder` with a search and slices both lists:

```python
class Solution:
    def buildTree(self, inorder: list[int], postorder: list[int]) -> TreeNode | None:
        if not postorder:
            return None
        root = TreeNode(postorder[-1])
        mid = inorder.index(postorder[-1])  # a scan
        root.left = self.buildTree(inorder[:mid], postorder[:mid])  # two copies
        root.right = self.buildTree(inorder[mid + 1 :], postorder[mid:-1])
        return root
```

The slice bounds are the error-prone part: the left subtree's post-order is `postorder[:mid]`
because it has `mid` values, and the right subtree's is everything after that except the root.

The cost: every call scans and copies all of its subtree's values, so each value is touched
once per ancestor, O(n · h) for height h. That is O(n log n) for a balanced tree and O(n²) for a
stick: a chain of 1,000 nodes above 7,000 more costs about 20 million element operations,
against about 8,000 steps below.

> **Interview tip.** The tests here don't time this version out: the scans and copies run inside
> fast built-ins, and the test trees stop at 1,000 levels. An interviewer still expects the O(n)
> solution below and will ask what the search and the slices cost.

## The key insight: read post-order backwards

As in [the pre-order version](#/algo/problem/a172_construct_binary_tree_from_preorder_and_inorder_traversal),
a dictionary from value to its index in `inorder` replaces the search, and the bounds `lo` and
`hi` of a subtree's range in `inorder` replace the slices.

That leaves `postorder`. Read backwards, post-order (left, right, node) becomes node, right
subtree, left subtree: the mirror image of pre-order. So if we build a node, then its whole
**right** subtree, then its whole left subtree, we create nodes in exactly the order of
`postorder` read from the end. One cursor that starts at the last index and only moves left
always points at the next node to create.

Example 1, one call at a time. `next` is the cursor into `postorder`; `lo` and `hi` bound the
call's range of `inorder`:

```array
label: postorder
values: 1 4 6 3 14 10 8
pointers: next=6
highlight: 6
caption: build(0, 6) takes 8
---
label: inorder
values: 1 3 4 6 8 10 14
pointers: lo=0 hi=6
highlight: 4
caption: 8 is at index 4: build the right side (5, 6) first, then (0, 3)
---
label: postorder
values: 1 4 6 3 14 10 8
pointers: next=5
highlight: 5
dim: 6
caption: build(5, 6) takes 10. Its right side (6, 6) then takes 14
---
label: inorder
values: 1 3 4 6 8 10 14
pointers: lo=5 hi=6
highlight: 5
dim: 0..4
caption: 10 is at index 5: right is build(6, 6), left build(5, 4) is empty
---
label: postorder
values: 1 4 6 3 14 10 8
pointers: next=3
highlight: 3
dim: 4..6
caption: the right subtree used 10 and 14. build(0, 3) takes 3
---
label: inorder
values: 1 3 4 6 8 10 14
pointers: lo=0 hi=3
highlight: 1
dim: 4..6
caption: 3 is at index 1: right is build(2, 3), left is build(0, 0)
```

The nodes appear in the order 8, 10, 14, 3, 6, 4, 1, which is `postorder` read backwards:

```tree
values: 8 3 10 1 6 null 14 null null 4
highlight: 8 10 14
caption: created first: the root, then its whole right subtree
---
values: 8 3 10 1 6 null 14 null null 4
highlight: 3 6 4
dim: 8 10 14
caption: then 3, and its right subtree before its left: 6, then 4
---
values: 8 3 10 1 6 null 14 null null 4
highlight: 1
dim: 8 10 14 3 6 4
caption: and 1 last: it was first in postorder
```

## The solution

```solution
```

Why it works: by induction on the size of the range. An empty range is the empty tree. For a
non-empty range holding one subtree's values, the cursor points at that subtree's root, because
the root is last in the subtree's post-order and the cursor reads backwards. The root's position
splits the range, and building the right subtree consumes exactly its values, leaving the cursor
on the left subtree's root.

What to watch for:

- **Right before left.** This is the one line that differs from the pre-order version, and the
  easiest to get wrong by copying it. Building the left subtree first hands it the right
  subtree's root.
- **The cursor is shared** by every call (`nonlocal` in Python, a field in Java and C++). As a
  plain argument each call would get its own copy.
- **The base case is `lo > hi`.** A range of one value is a leaf, and it still needs its node.

## Complexity

- **Time: O(n).** The dictionary takes O(n) to build, and each of the n calls that creates a node
  does O(1) work; the n + 1 calls for empty subtrees return at once.
- **Space: O(n)** for the dictionary, plus O(h) for the recursion: O(log n) when balanced, O(n)
  for a stick. The tests stop at 1,000 levels, which recursion handles in every language here.

## Pitfalls and variations

- **Off-by-one slices.** In the slicing version, the right subtree's post-order is
  `postorder[mid:-1]`, not `postorder[mid + 1:]`: the left subtree takes positions `0` to
  `mid - 1` of `postorder`, and the root is the last value, not the one at `mid`.
- **Slices with the dictionary** still copy O(subtree) values per call, so O(n · h) again. Pass
  indices.
- **Duplicates** make the answer ambiguous. Ask, and assume distinct values.
- **Pre-order and post-order** together don't fix a tree: `[1, 2]` and `[2, 1]` fit 2 as either
  child of 1. They do fix it when every node has zero or two children (a full binary tree):
  then the value after the root in pre-order is the left child, and its position in post-order
  says how big the left subtree is.
- **Iteratively.** Walk `postorder` backwards with a stack: each new value is the right child of
  the stack's top until the top equals the current value of `inorder` read backwards; then pop
  while they match and make the new value the left child of the last node popped. O(n), no
  dictionary.
- **Related:** [Serialize and Deserialize Binary Tree](#/algo/problem/a174_serialize_and_deserialize_binary_tree)
  picks its own format so that one list is enough, and the
  [tree traversals](#/algo/learn/data-structures/tree-traversals) page compares the orders.
