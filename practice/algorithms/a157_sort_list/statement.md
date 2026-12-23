Given the `head` of a singly linked list, sort its nodes into ascending order of value and return
the head of the sorted list.

**Example 1**

```
Input:  head = [3, -1, 4, 1, 5]
Output: [-1, 1, 3, 4, 5]
```

```linkedlist
values: 3 -1 4 1 5
caption: before
---
values: -1 1 3 4 5
caption: after: the same five nodes, relinked in ascending order
```

**Example 2**

```
Input:  head = [2, 2, 1]
Output: [1, 2, 2]
```

Equal values simply end up next to each other.

**Example 3**

```
Input:  head = []
Output: []
```

An empty list is already sorted.

**Constraints**

- The list has between 0 and 5 × 10^4 nodes.
- `-10^5 <= Node.val <= 10^5`

**Follow-up:** can you sort in O(n log n) time while using only O(1) extra memory?
