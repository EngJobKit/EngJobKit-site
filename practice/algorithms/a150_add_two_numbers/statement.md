You are given two non-empty linked lists, `l1` and `l2`, each holding a non-negative integer
with one decimal digit per node. The digits are stored in **reverse order**: the head holds the
ones digit, the next node the tens digit, and so on. Add the two numbers and return the sum as a
linked list in the same form.

Neither number has leading zeros, except the number 0 itself, which is the single node `[0]`.

**Example 1**

```
Input:  l1 = [7, 3, 2], l2 = [5, 8]
Output: [2, 2, 3]
```

`l1` is 237 and `l2` is 85. Their sum is 322, which is written ones digit first.

```linkedlist
label: l1
values: 7 3 2
caption: 237
---
label: l2
values: 5 8
caption: 85
---
label: sum
values: 2 2 3
caption: 322
```

**Example 2**

```
Input:  l1 = [0], l2 = [0]
Output: [0]
```

**Example 3**

```
Input:  l1 = [9, 9, 9], l2 = [1]
Output: [0, 0, 0, 1]
```

999 + 1 = 1000: the sum has one more digit than either number.

**Constraints**

- Each list has between 1 and 10^4 nodes.
- `0 <= Node.val <= 9`
- The last node of each list is not 0, unless the list is `[0]`.
