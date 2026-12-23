Given the `head` of a singly linked list and a value `x`, rearrange the list so that every node
whose value is less than `x` comes before every node whose value is greater than or equal to `x`.
Inside each of the two groups, keep the nodes in the order they had in the original list. Return
the head of the rearranged list.

**Example 1**

```
Input:  head = [5, 1, 8, 3, 6, 2], x = 4
Output: [1, 3, 2, 5, 8, 6]
```

The values below 4 are 1, 3 and 2, in that order; the rest are 5, 8 and 6. Each group keeps its
original order.

```linkedlist
values: 5 1 8 3 6 2
highlight: 1 3 5
caption: before: the values below x = 4 are highlighted
---
values: 1 3 2 5 8 6
highlight: 0 1 2
caption: after: the small values first, both groups in their original order
```

**Example 2**

```
Input:  head = [4, 7, 4, 1], x = 4
Output: [1, 4, 7, 4]
```

A value equal to `x` belongs to the second group, so only 1 moves forward.

**Example 3**

```
Input:  head = [2, 3], x = 9
Output: [2, 3]
```

Every value is below 9, so nothing moves.

**Constraints**

- The list has between 0 and 5 × 10^4 nodes.
- `-100 <= Node.val <= 100`
- `-200 <= x <= 200`
