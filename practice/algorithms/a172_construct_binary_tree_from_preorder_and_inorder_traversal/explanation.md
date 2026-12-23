## Understand the problem

Each traversal tells you something the other doesn't:

- **Pre-order** visits a node before anything below it, so `preorder[0]` is the root, and every
  subtree's values appear together, root first.
- **In-order** visits the whole left subtree, then the node, then the whole right subtree. Once
  you know a subtree's root, its position in `inorder` splits the subtree's values into left and
  right.

On Example 1, the root is 5. It sits at position 3 of `inorder`, so the left subtree has three
values (1, 2, 4) and the right subtree three (9, 10, 11). In `preorder`, the root is followed by
the left subtree's three values and then the right subtree's three:

```array
label: preorder
values: 5 2 1 4 9 11 10
highlight: 0
caption: the first value is the root: 5
---
label: inorder
values: 1 2 4 5 9 10 11
highlight: 3
caption: 5 is at position 3: three values on its left, three on its right
---
label: preorder
values: 5 2 1 4 9 11 10
highlight: 1..3
dim: 0
caption: so the 3 values after the root are the left subtree's pre-order
```

Each part is the same problem again: `preorder = [2, 1, 4]` with `inorder = [1, 2, 4]` gives 2
with children 1 and 4, and `[9, 11, 10]` with `[9, 10, 11]` gives 9 with a right child 11, whose
left child is 10.

Edge cases: an empty pair of lists is the empty tree, and one value is a single node. Sticks are
worth testing because the split is lopsided: a root last in `inorder` has only a left subtree.
Ask about duplicates in an interview: with `preorder = [1, 1]` and `inorder = [1, 1]` the second
1 could be either child, so the values must be distinct for the answer to be unique. Neither
traversal alone is enough (Example 2), and neither is pre-order with post-order: `[1, 2]` and
`[2, 1]` fit both a left child and a right child.

## Brute force: search and slice

The paragraph above, written literally, finds the root in `inorder` with a search and slices
both lists for the recursive calls:

```python
class Solution:
    def buildTree(self, preorder: list[int], inorder: list[int]) -> TreeNode | None:
        if not preorder:
            return None
        root = TreeNode(preorder[0])
        mid = inorder.index(preorder[0])  # a scan
        root.left = self.buildTree(preorder[1 : mid + 1], inorder[:mid])  # two copies
        root.right = self.buildTree(preorder[mid + 1 :], inorder[mid + 1 :])
        return root
```

It is correct, and its cost hides in the built-ins (see
[operations that hide a loop](#/algo/learn/complexity/python-operations-that-hide-a-loop)).
Every call scans and copies all the values of its subtree, so a node's value is touched once for
each of its ancestors: O(n · h) for n nodes and height h. That is O(n log n) for a balanced tree
but O(n²) for a stick: a chain of 1,000 nodes above 7,000 more costs about 20 million element
operations, against about 8,000 steps for the solution below.

> **Interview tip.** The tests here don't time this version out. Its scans and copies run inside
> fast built-ins, and the test trees stop at 1,000 levels, so it finishes in time. An interviewer
> still expects the O(n) solution, and will ask what the search and the slices cost.

## The key insight: look positions up, and let pre-order feed the nodes

Two changes remove all the repeated work.

**Look the root up instead of searching.** The values are distinct, so a dictionary from each
value to its index in `inorder`, built once in O(n), finds any root's split point in O(1). (A
[hash map](#/algo/learn/data-structures/hash-maps-and-sets) trades O(n) memory for the scans.)

**Pass bounds instead of slices.** A subtree's values always form one contiguous range of
`inorder`, so `build(lo, hi)` can describe the subtree by that range. And `preorder` needs no
bounds at all: if we build a node, then its whole left subtree, then its whole right subtree, we
create nodes in exactly pre-order. The next node to create is then always the next value of
`preorder`, so a single cursor that only moves forward replaces the slices.

Here is Example 1, one call at a time. `next` is the cursor into `preorder`; `lo` and `hi` bound
the call's range of `inorder`:

```array
label: preorder
values: 5 2 1 4 9 11 10
pointers: next=0
highlight: 0
caption: build(0, 6) takes 5 from preorder
---
label: inorder
values: 1 2 4 5 9 10 11
pointers: lo=0 hi=6
highlight: 3
caption: 5 is at index 3: left is build(0, 2), right is build(4, 6)
---
label: preorder
values: 5 2 1 4 9 11 10
pointers: next=1
highlight: 1
dim: 0
caption: build(0, 2) takes the next value, 2
---
label: inorder
values: 1 2 4 5 9 10 11
pointers: lo=0 hi=2
highlight: 1
dim: 3..6
caption: 2 is at index 1: build(0, 0) gives 1, build(2, 2) gives 4
---
label: preorder
values: 5 2 1 4 9 11 10
pointers: next=4
highlight: 4
dim: 0..3
caption: the left subtree used 2, 1, 4. build(4, 6) takes 9
---
label: inorder
values: 1 2 4 5 9 10 11
pointers: lo=4 hi=6
highlight: 4
dim: 0..3
caption: 9 is at index 4: nothing on its left, build(5, 6) on its right
```

The left subtree's calls used up exactly its three values of `preorder`, so when the right
subtree's call starts, the cursor already points at the right subtree's root. The finished tree,
with each node marked as it was created:

```tree
values: 5 2 9 1 4 null 11 null null null null 10
highlight: 5 2 1
caption: created first: 5, then 2, then 1, going down the left side
---
values: 5 2 9 1 4 null 11 null null null null 10
highlight: 4 9
dim: 5 2 1
caption: then 4 (2's right child) and 9 (the root's right child)
---
values: 5 2 9 1 4 null 11 null null null null 10
highlight: 11 10
dim: 5 2 1 4 9
caption: then 11 and its left child 10: pre-order, as in preorder
```

## The solution

```solution
```

Why it works: by induction on the size of the range. An empty range is the empty tree. For a
non-empty range whose values are one subtree's, the cursor points at that subtree's root (it
comes first in the subtree's pre-order). Its position in `inorder` splits the range into the
left subtree's values and the right subtree's, and building the left subtree consumes exactly
its values from `preorder`, which leaves the cursor at the right subtree's root.

What to watch for:

- **Build the left subtree first.** Swap the two recursive calls and the cursor hands the left
  subtree's root to the right subtree.
- **The cursor must be shared.** In Python, `nonlocal` (or an attribute on `self`) makes every
  call see one counter. Passing it as a plain argument gives each call its own copy, and the
  right subtree starts at the wrong value.
- **The base case is `lo > hi`**, an empty range. `lo == hi` is a single leaf and still needs
  its node.

## Complexity

- **Time: O(n).** Building the dictionary is O(n), and each call creates one node with O(1)
  work: a lookup and two calls. There are n calls that create a node and n + 1 that return
  `None` straight away.
- **Space: O(n)** for the dictionary (and for the tree, which is the output), plus O(h) for the
  recursion: O(log n) when the tree is balanced, O(n) for a stick. The tests are at most 1,000
  levels deep, which recursion handles in every language here; for deeper trees, see the
  iterative version below.

## Pitfalls and variations

- **Duplicates.** `inorder.index` returns the first match, which may be the wrong node. Say up
  front that the values must be distinct, or the tree isn't unique.
- **Slicing "for readability".** Even with the dictionary, `preorder[1 : mid + 1]` copies the
  subtree, so the slices alone bring back O(n · h). Pass indices.
- **Inorder and postorder.** Post-order lists the root last, so read `postorder` from the end
  with a cursor moving backwards. That meets the nodes in the order node, right subtree, left
  subtree, so build the right subtree first: see
  [Construct Binary Tree from Inorder and Postorder Traversal](#/algo/problem/a176_construct_binary_tree_from_inorder_and_postorder_traversal).
- **Without recursion.** Walk `preorder` with a stack of the nodes still waiting for a right
  child. Each new value is the left child of the stack's top, until the top's value is the next
  one in `inorder`: then pop while the top matches `inorder`, and the new value is the right
  child of the last node popped. Every node is pushed and popped once, so it is O(n) with no
  dictionary.
- **A binary search tree from its pre-order alone.** In-order of a BST is just the sorted
  values, so pre-order is enough. Better still, pass down the range of values a subtree may hold
  and build in O(n) without sorting.
- **The reverse direction** is [Serialize and Deserialize Binary Tree](#/algo/problem/a174_serialize_and_deserialize_binary_tree):
  there you choose the format, and a pre-order list with a marker for every missing child pins
  the tree down by itself.
- More on the visiting orders in
  [tree traversals](#/algo/learn/data-structures/tree-traversals).
