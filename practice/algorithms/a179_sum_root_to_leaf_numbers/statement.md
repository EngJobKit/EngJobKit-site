Every node of a binary tree holds a single digit, 0 to 9. Reading the digits along a path from
the root down to a leaf, top to bottom, spells out a number: the path 2 → 0 → 3 spells 203.
Given the `root`, return the sum of the numbers spelled by all the root-to-leaf paths. A leaf is
a node with no children.

Trees are written in level order: the root, then each level left to right, with `None` where a
child is missing.

**Example 1**

```
Input:  root = [7, 2, 5]
Output: 147
```

The two leaves give 72 and 75, and 72 + 75 = 147.

**Example 2**

```
Input:  root = [2, 0, 4, 3, None, None, 8]
Output: 451
```

The paths spell 203 and 248. A 0 in the middle is a digit like any other.

```tree
values: 2 0 4 3 null null 8
highlight: 2 0 3
caption: 2 → 0 → 3 spells 203; the other path spells 248
```

**Example 3**

```
Input:  root = [0, 1]
Output: 1
```

The only path spells 01, which is the number 1. The root is not a leaf, since it has a child, so
it doesn't count as a number of its own.

**Constraints**

- The tree has between 1 and 1,000 nodes and is at most 10 levels deep.
- `0 <= Node.val <= 9`
- The answer fits in a signed 32-bit integer.
