Given the `head` of a singly linked list, regroup its nodes so that all the nodes at **odd
positions** come first, followed by all the nodes at **even positions**, and return the head of
the result. Positions count from 1 at the head, so the head is odd, the second node is even, and so
on. Inside each group, keep the nodes in their original order.

The groups go by position, not by the values stored in the nodes. Relink the existing nodes using
O(1) extra space, in O(n) time.

**Example 1**

```
Input:  head = [10, 20, 30, 40, 50]
Output: [10, 30, 50, 20, 40]
```

Positions 1, 3 and 5 hold 10, 30 and 50; positions 2 and 4 hold 20 and 40.

```linkedlist
values: 10 20 30 40 50
highlight: 0 2 4
caption: before: the nodes at odd positions are highlighted
---
values: 10 30 50 20 40
highlight: 0 1 2
caption: after: odd positions first, then even, each group in order
```

**Example 2**

```
Input:  head = [4, 8, 1, 6, 2, 7]
Output: [4, 1, 2, 8, 6, 7]
```

4 sits at position 1, so it is in the odd group even though the value is even.

**Example 3**

```
Input:  head = [9, 3]
Output: [9, 3]
```

One node in each group: nothing moves.

**Constraints**

- The list has between 0 and 5 × 10^4 nodes.
- `-10^6 <= Node.val <= 10^6`
