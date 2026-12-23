Given an integer array `nums` sorted in strictly increasing order, build a **height-balanced
binary search tree** holding exactly its values, and return its root.

- **Binary search tree:** every value in a node's left subtree is smaller than the node's value,
  and every value in its right subtree is larger.
- **Height-balanced:** at every node, the heights of the left and right subtrees differ by at most
  one.

Usually several trees qualify. Any of them is accepted: the tests check the two rules, not one
particular shape. Trees are written in level order: the root, then each level left to right, with
`None` where a child is missing.

**Example 1**

```
Input:  nums = [-6, -2, 0, 5, 11]
Output: [0, -6, 5, None, -2, None, 11]
```

0 is in the middle, with the two smaller values on its left and the two larger on its right.
`[0, -2, 11, -6, None, 5]` is just as good.

```tree
values: 0 -6 5 null -2 null 11
caption: one right answer: every node's subtrees differ in height by at most one
---
values: 0 -2 11 -6 null 5
caption: another right answer
```

**Example 2**

```
Input:  nums = [4, 8]
Output: [4, None, 8]
```

Either value can be the root: `[8, 4]` is also accepted.

**Example 3**

```
Input:  nums = [3, 9, 12, 15, 20, 31, 40]
Output: [15, 9, 31, 3, 12, 20, 40]
```

Seven values fill three levels exactly.

```tree
values: 15 9 31 3 12 20 40
caption: a perfect tree of seven values
```

**Constraints**

- `1 <= nums.length <= 10^4`
- `-10^4 <= nums[i] <= 10^4`
- `nums` is sorted in strictly increasing order.
