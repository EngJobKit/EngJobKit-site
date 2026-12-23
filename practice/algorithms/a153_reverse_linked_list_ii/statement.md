Given the `head` of a singly linked list and two positions `left <= right`, reverse the nodes
from position `left` to position `right`, and return the head of the changed list. Positions
count from 1 at the head. The nodes before `left` and after `right` keep their order.

Change the `next` pointers of the existing nodes; don't just swap values.

**Example 1**

```
Input:  head = [10, 20, 30, 40, 50, 60], left = 2, right = 5
Output: [10, 50, 40, 30, 20, 60]
```

```linkedlist
values: 10 20 30 40 50 60
highlight: 1..4
caption: before: positions 2 to 5
---
values: 10 50 40 30 20 60
highlight: 1..4
caption: after: that stretch is reversed; 10 and 60 stay where they are
```

**Example 2**

```
Input:  head = [3, 1, 4], left = 1, right = 3
Output: [4, 1, 3]
```

The stretch is the whole list, so the head changes.

**Example 3**

```
Input:  head = [8], left = 1, right = 1
Output: [8]
```

**Constraints**

- The list has `n` nodes, with `1 <= n <= 3 × 10^4`.
- `-1000 <= Node.val <= 1000`
- `1 <= left <= right <= n`

**Follow-up:** can you do it in one pass over the list?
