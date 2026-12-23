Given the `head` of a singly linked list and a positive integer `k`, split the list into
consecutive groups of `k` nodes from the front and reverse the order of the nodes inside each
group. If the last group has fewer than `k` nodes, leave it as it is. Return the head of the
changed list.

Rearrange the nodes themselves by changing `next` pointers; don't just swap values.

**Example 1**

```
Input:  head = [1, 2, 3, 4, 5, 6, 7], k = 3
Output: [3, 2, 1, 6, 5, 4, 7]
```

```linkedlist
values: 1 2 3 4 5 6 7
highlight: 0..2
caption: before: two full groups of 3, and 7 left over
---
values: 3 2 1 6 5 4 7
highlight: 0..2
caption: after: each full group is reversed, and 7 stays where it was
```

**Example 2**

```
Input:  head = [10, 20, 30, 40], k = 2
Output: [20, 10, 40, 30]
```

The length is a multiple of `k`, so every node is in a full group.

**Example 3**

```
Input:  head = [5, 6, 7], k = 1
Output: [5, 6, 7]
```

Reversing groups of one node changes nothing.

**Constraints**

- The list has `n` nodes, with `1 <= k <= n <= 3 × 10^4`.
- `0 <= Node.val <= 1000`

**Follow-up:** can you do it with O(1) extra memory?
