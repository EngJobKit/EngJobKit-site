Given the `head` of a singly linked list and a non-negative integer `k`, rotate the list to the
right by `k` places and return the new head. Rotating right by one place moves the last node to
the front of the list; rotating by `k` does that `k` times.

`k` can be much larger than the length of the list.

**Example 1**

```
Input:  head = [10, 20, 30, 40, 50], k = 2
Output: [40, 50, 10, 20, 30]
```

```linkedlist
values: 10 20 30 40 50
highlight: 3 4
caption: before: the last two nodes move to the front
---
values: 40 50 10 20 30
highlight: 0 1
caption: after rotating right by 2
```

**Example 2**

```
Input:  head = [6, 7, 8], k = 7
Output: [8, 6, 7]
```

Every 3 rotations bring the list back to where it started, so rotating by 7 is the same as
rotating by 1.

**Example 3**

```
Input:  head = [], k = 3
Output: []
```

**Constraints**

- The list has between 0 and 3 × 10^4 nodes.
- `-100 <= Node.val <= 100`
- `0 <= k <= 2 × 10^9`
