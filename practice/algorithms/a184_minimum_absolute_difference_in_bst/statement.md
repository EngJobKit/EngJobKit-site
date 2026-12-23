Given the `root` of a **binary search tree**, return the smallest absolute difference between the
values of any two different nodes.

In a binary search tree, every value in a node's left subtree is smaller than the node's value and
every value in its right subtree is larger, so all the values are different.

Trees are written in level order: the root, then each level left to right, with `None` where a
child is missing.

**Example 1**

```
Input:  root = [10, 5, 16, 2, 7, None, 20]
Output: 2
```

The values in order are 2, 5, 7, 10, 16, 20. The closest two are 5 and 7.

```tree
values: 10 5 16 2 7 null 20
highlight: 5 7
caption: 7 - 5 = 2
```

**Example 2**

```
Input:  root = [50, 30, 80, None, 45, 60]
Output: 5
```

The closest pair, 45 and 50, are not parent and child: 45 hangs below 30, in the root's left
subtree.

```tree
values: 50 30 80 null 45 60
highlight: 50 45
caption: 50 - 45 = 5
```

**Example 3**

```
Input:  root = [1, None, 100000]
Output: 99999
```

With only two nodes there is only one pair.

**Constraints**

- The tree has between 2 and 10^4 nodes and is at most 1,000 levels deep.
- `0 <= Node.val <= 10^5`
- The tree is a valid binary search tree.
