You are given the `root` of a **binary search tree** (BST) and a value `key`. Delete the node that
holds `key`, if there is one, and return the root of the tree that remains, which must still be a
BST. In a BST, every value in a node's left subtree is smaller than the node's value, and every
value in its right subtree is larger.

The root can change (when you delete it, for example), which is why the method returns it. When
the deleted node has two children, more than one tree is correct: the tests accept any BST that
holds exactly the original values minus `key`.

Trees are written in level order: the root, then each level left to right, with `None` where a
child is missing.

**Example 1**

```
Input:  root = [50, 30, 70, 20, 40, 60, 80], key = 30
Output: [50, 40, 70, 20, None, 60, 80]
```

30 has two children. 40, the smallest value in its right subtree, takes its place. Moving 20 up
instead, `[50, 20, 70, None, 40, 60, 80]`, is also accepted.

```tree
values: 50 30 70 20 40 60 80
highlight: 30
caption: before: 30 has two children
---
values: 50 40 70 20 null 60 80
highlight: 40
caption: after: 40 is larger than 20 and smaller than 50, so it fits in 30's place
```

**Example 2**

```
Input:  root = [10, 5, 15, None, 7, None, 20], key = 15
Output: [10, 5, 20, None, 7]
```

15 has one child, 20, which moves up into its place.

```tree
values: 10 5 15 null 7 null 20
highlight: 15
caption: before
---
values: 10 5 20 null 7
highlight: 20
caption: after
```

**Example 3**

```
Input:  root = [10, 5, 15], key = 12
Output: [10, 5, 15]
```

12 isn't in the tree, so nothing changes.

**Constraints**

- The tree has between 0 and 10^4 nodes and is at most 1,000 levels deep.
- `-10^5 <= Node.val <= 10^5`, and all the values are different.
- `root` is a binary search tree.
- `-10^5 <= key <= 10^5`

Can you do it in O(h) time, where h is the height of the tree?
