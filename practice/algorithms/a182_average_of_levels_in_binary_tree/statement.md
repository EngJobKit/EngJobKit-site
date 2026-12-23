Given the `root` of a binary tree, return the **average value of the nodes on each level**, as a
list of floats from the root's level down. An average is accepted if it is within 10^-5 of the
exact value (within 10^-5 times the value, for values larger than 1).

Trees are written in level order: the root, then each level left to right, with `None` where a
child is missing.

**Example 1**

```
Input:  root = [4, 7, 2, 1, None, 6, 9]
Output: [4.0, 4.5, 5.33333]
```

The levels are [4], [7, 2] and [1, 6, 9]. Their averages are 4 / 1, 9 / 2 and 16 / 3.

```tree
values: 4 7 2 1 null 6 9
highlight: 1 6 9
caption: the third level: (1 + 6 + 9) / 3 = 5.33333...
```

**Example 2**

```
Input:  root = [-3, 8, 5, None, 10]
Output: [-3.0, 6.5, 10.0]
```

10 is the right child of 8 and the only node on the third level.

```tree
values: -3 8 5 null 10
highlight: 8 5
caption: the second level: (8 + 5) / 2 = 6.5
```

**Example 3**

```
Input:  root = [2147483647, 2147483647, 2147483647]
Output: [2147483647.0, 2147483647.0]
```

Both values on the second level are 2^31 - 1, so their average is too. Their sum does not fit in
a 32-bit integer.

**Constraints**

- The tree has between 1 and 10^4 nodes and is at most 1,000 levels deep.
- `-2^31 <= Node.val <= 2^31 - 1`
