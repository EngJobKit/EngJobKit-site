Implement an iterator that hands out the values of a binary search tree in increasing order, one
value per call. In a **binary search tree** (BST), every node's left subtree holds only smaller
values and its right subtree only larger ones. Implement the class `BSTIterator`:

- `BSTIterator(root)` gets the root of the tree, which may be empty.
- `next()` returns the smallest value that hasn't been returned yet. The first call returns the
  smallest value in the tree.
- `hasNext()` returns `True` if a value is left to return, and `False` otherwise. It doesn't move
  the iterator.

`next()` is only called when a value is left. Aim for `next()` and `hasNext()` in O(1) time on
average, using O(h) memory for a tree of height `h`: not a copy of all its values.

Trees are written in level order: the root, then each level from left to right, with `None` where
a child is missing. Each test makes a sequence of calls on one new `BSTIterator` and checks what
every call returns; in the examples, `->` shows a call's result.

**Example 1**

```
BSTIterator([8, 3, 12, 1, 5, None, 15])
next()      -> 1
next()      -> 3
hasNext()   -> True
next()      -> 5
next()      -> 8
next()      -> 12
hasNext()   -> True
next()      -> 15
hasNext()   -> False
```

```tree
values: 8 3 12 1 5 null 15
highlight: 1
caption: the values come out 1 3 5 8 12 15: the leftmost node first
```

After `15`, every value has been returned, so `hasNext()` is `False`.

**Example 2**

```
BSTIterator([4, None, 9, 6])
hasNext()   -> True
next()      -> 4
next()      -> 6
next()      -> 9
hasNext()   -> False
```

```tree
values: 4 null 9 6
highlight: 4
caption: the root has no left subtree, so it is the smallest
```

`6` is in the left subtree of `9`, so it comes before `9`.

**Constraints**

- The tree has between 0 and 10^4 nodes and is at most 1,000 levels deep.
- `0 <= Node.val <= 10^6`, and no two nodes have the same value.
- `next()` is only called when a value is left to return.
- At most `2 * 10^4` calls to `next()` and `hasNext()` in total.
