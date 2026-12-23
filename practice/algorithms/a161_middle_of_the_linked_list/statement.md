Given the `head` of a non-empty singly linked list, return its **middle node**. When the list has
an even number of nodes there are two central nodes; return the **second** of them.

Return the node itself, not its value. The tests read the result like any returned list: starting
at the node you return and following `next` to the end. So returning the middle node of
`[4, 2, 9, 6, 1]` shows as `[9, 6, 1]`.

**Example 1**

```
Input:  head = [4, 2, 9, 6, 1]
Output: [9, 6, 1]
```

Five nodes: the middle is the third, 9. The output is the list from 9 onwards.

```linkedlist
values: 4 2 9 6 1
highlight: 2
caption: the middle node is 9; read from there, the list is [9, 6, 1]
```

**Example 2**

```
Input:  head = [8, 3, 5, 7]
Output: [5, 7]
```

Four nodes: the central pair is 3 and 5, and the second of them is 5.

```linkedlist
values: 8 3 5 7
highlight: 2
caption: two central nodes, 3 and 5: return the second
```

**Example 3**

```
Input:  head = [6]
Output: [6]
```

A one-node list is its own middle.

**Constraints**

- The list has between 1 and 5 × 10^4 nodes.
- `1 <= Node.val <= 100`
