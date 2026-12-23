Given the `head` of a linked list sorted in ascending order, delete every node whose value
appears more than once, so that only the values that appear exactly once remain. Return the head
of the resulting list, which is still sorted.

This is stricter than keeping one copy of each value: if a value is repeated, all of its copies
go.

**Example 1**

```
Input:  head = [1, 2, 2, 3, 4, 4, 4, 5]
Output: [1, 3, 5]
```

```linkedlist
values: 1 2 2 3 4 4 4 5
dim: 1 2 4..6
caption: before: 2 and 4 are repeated, so every copy of them goes
---
values: 1 3 5
caption: after: only the values that appeared once
```

**Example 2**

```
Input:  head = [7, 7, 7, 8, 9]
Output: [8, 9]
```

The run of 7s at the front is deleted, so the head changes.

**Example 3**

```
Input:  head = [2, 2]
Output: []
```

Every node is deleted; return `None`.

**Constraints**

- The list has between 0 and 3 × 10^4 nodes.
- `-10^5 <= Node.val <= 10^5`
- The list is sorted in ascending order.
