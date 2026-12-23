You are given the `head` of a singly linked list with an **even** number of nodes, `n`. Number the
nodes from 0 at the head. Node `i` and node `n - 1 - i` are **twins**: the first node and the last
are twins, the second and the second-to-last, and so on, until the two middle nodes pair up.

The **twin sum** of a pair is the sum of their two values. Return the largest twin sum in the list.

**Example 1**

```
Input:  head = [3, 8, 2, 6]
Output: 10
```

The twin pairs are (3, 6) with sum 9 and (8, 2) with sum 10. The largest is 10.

```linkedlist
values: 3 8 2 6
highlight: 1 2
caption: twins pair up from the outside in: (3, 6) = 9 and (8, 2) = 10
```

**Example 2**

```
Input:  head = [7, 1, 1, 4, 2, 5]
Output: 12
```

The pairs are (7, 5), (1, 2) and (1, 4), with sums 12, 3 and 5.

**Example 3**

```
Input:  head = [9, 9]
Output: 18
```

Two nodes form one pair.

**Constraints**

- The number of nodes is even, between 2 and 10^5.
- `1 <= Node.val <= 10^5`
