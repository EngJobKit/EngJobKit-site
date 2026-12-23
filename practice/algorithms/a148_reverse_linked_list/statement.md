Given the `head` of a singly linked list, reverse the list and return the head of the reversed
list. The first node becomes the last, the last becomes the first, and every arrow points the
other way.

Rearrange the existing nodes by changing their `next` pointers; don't build a second list.

**Example 1**

```
Input:  head = [3, 8, 1, 6]
Output: [6, 1, 8, 3]
```

```linkedlist
values: 3 8 1 6
caption: before
---
values: 6 1 8 3
caption: after: the old tail, 6, is the new head
```

**Example 2**

```
Input:  head = [4, 9]
Output: [9, 4]
```

**Example 3**

```
Input:  head = []
Output: []
```

An empty list reverses to an empty list, so return `None`.

**Constraints**

- The list has between 0 and 3 × 10^4 nodes.
- `-5000 <= Node.val <= 5000`

**Follow-up:** can you write it both iteratively and recursively?
