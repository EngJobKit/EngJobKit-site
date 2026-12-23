Given the `head` of a singly linked list, swap every two adjacent nodes and return the head of the
result: the first node trades places with the second, the third with the fourth, and so on. If the
list has an odd number of nodes, the last one stays where it is.

Swap the **nodes**, by changing `next` pointers; don't change the values stored in them. (The
tests can only see the order of the values, but an interviewer will check how you did it.)

**Example 1**

```
Input:  head = [5, 6, 7, 8]
Output: [6, 5, 8, 7]
```

```linkedlist
values: 5 6 7 8
highlight: 0 1
caption: before: the pairs are (5, 6) and (7, 8)
---
values: 6 5 8 7
highlight: 0 1
caption: after: each pair swapped
```

**Example 2**

```
Input:  head = [1, 2, 3]
Output: [2, 1, 3]
```

3 has no partner, so it stays last.

**Example 3**

```
Input:  head = []
Output: []
```

**Constraints**

- The list has between 0 and 1,000 nodes.
- `0 <= Node.val <= 100`
