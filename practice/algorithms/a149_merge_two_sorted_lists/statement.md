You are given the heads of two linked lists, `list1` and `list2`, each sorted in non-decreasing
order. Merge them into one sorted linked list made of the nodes of both lists, and return its
head.

Splice the existing nodes together by changing their `next` pointers; there's no need to create
new nodes. Equal values from both lists all stay in the result.

**Example 1**

```
Input:  list1 = [2, 5, 9], list2 = [1, 5, 6, 10]
Output: [1, 2, 5, 5, 6, 9, 10]
```

```linkedlist
label: list1
values: 2 5 9
---
label: list2
values: 1 5 6 10
---
label: merged
values: 1 2 5 5 6 9 10
highlight: 1 2 5
caption: list1's nodes (highlighted) spliced between list2's
```

Both 5s are kept.

**Example 2**

```
Input:  list1 = [], list2 = [3, 4]
Output: [3, 4]
```

With one list empty, the answer is the other list.

**Example 3**

```
Input:  list1 = [], list2 = []
Output: []
```

**Constraints**

- Each list has between 0 and 2 × 10^4 nodes.
- `-10^4 <= Node.val <= 10^4`
- Both lists are sorted in non-decreasing order.
