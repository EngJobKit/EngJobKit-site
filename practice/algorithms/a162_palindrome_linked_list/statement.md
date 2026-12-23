Given the `head` of a singly linked list, return `True` if its values read the same from the head
to the tail as from the tail to the head (a **palindrome**), and `False` otherwise.

**Example 1**

```
Input:  head = [3, 7, 7, 3]
Output: True
```

Read backwards, the values are 3, 7, 7, 3 again.

```linkedlist
values: 3 7 7 3
highlight: 0 3
caption: the first and last values match, and so do the two in the middle
```

**Example 2**

```
Input:  head = [2, 5, 0, 5, 2]
Output: True
```

With an odd length, the middle value (0) has nothing to match and doesn't matter.

**Example 3**

```
Input:  head = [1, 4, 2, 1]
Output: False
```

Backwards it reads 1, 2, 4, 1: the second values differ.

**Constraints**

- The list has between 1 and 10^5 nodes.
- `0 <= Node.val <= 9`

**Follow-up:** can you do it in O(n) time and O(1) extra space?
