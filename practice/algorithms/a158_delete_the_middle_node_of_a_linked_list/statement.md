Given the `head` of a singly linked list, delete its **middle node** and return the head of the
changed list.

In a list of `n` nodes, the middle node is the one at index `⌊n / 2⌋`, counting from 0 at the
head. With an even number of nodes there are two central nodes, and the middle is the second of
them:

| `n` | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| index of the middle | 0 | 1 | 1 | 2 | 2 | 3 |

**Example 1**

```
Input:  head = [2, 9, 4, 7, 1]
Output: [2, 9, 7, 1]
```

Five nodes: the middle is at index 2, the node holding 4.

```linkedlist
values: 2 9 4 7 1
highlight: 2
caption: before: index ⌊5 / 2⌋ = 2 is the middle
---
values: 2 9 7 1
caption: after
```

**Example 2**

```
Input:  head = [6, 3, 8, 5]
Output: [6, 3, 5]
```

Four nodes: the central pair is 3 and 8, and the middle is the second of them, index 2.

**Example 3**

```
Input:  head = [7]
Output: []
```

A single node is its own middle. Deleting it leaves an empty list, so return `None`.

**Constraints**

- The list has between 1 and 10^5 nodes.
- `1 <= Node.val <= 10^5`
