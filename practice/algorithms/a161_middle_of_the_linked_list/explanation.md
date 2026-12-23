## Understand the problem

The middle of `n` nodes is the node at index `n // 2`, counting from 0:

| `n` | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| index of the middle | 0 | 1 | 1 | 2 | 2 | 3 |

For odd `n` that is the true center. For even `n` there are two central nodes and the problem
asks for the **second**. Return the node, not its value: the result is "the list from the middle
on", which is why the tests show `[9, 6, 1]` for Example 1.

Edge cases: one node (it is the middle), two nodes (the second one), and repeated values, which
mean you must find the middle by position.

## Brute force

**Count, then walk.** One pass counts `n`, a second walks `n // 2` steps from the head. **O(n)
time, O(1) space**, and correct.

**Or keep an array of the nodes** and return `nodes[len(nodes) // 2]`. O(n) time and O(n) space.

Both are already O(n), so no time limit can tell them apart from the one-pass solution, and the
tests don't try. But the interviewer asking this Easy question wants the **fast and slow
pointers**: it's the building block for half a dozen harder list problems, and "can you do it in
one pass?" is the follow-up to the counting answer.

## The key insight: one runner twice as fast

Start two pointers at the head. Each step, `slow` moves one node and `fast` moves two. After `k`
steps, `slow` is at index `k` and `fast` at index `2k`: `slow` is always exactly halfway to `fast`.
So when `fast` reaches the end, `slow` is at the middle. See
[fast and slow pointers](#/algo/learn/patterns/fast-and-slow-pointers).

Odd length, Example 1:

```linkedlist
values: 4 2 9 6 1
pointers: slow=0 fast=0
caption: both start at the head
---
values: 4 2 9 6 1
pointers: slow=1 fast=2
---
values: 4 2 9 6 1
pointers: slow=2 fast=4
highlight: 2
caption: fast is on the last node and can't take two steps: slow is the middle
```

Even length, Example 2:

```linkedlist
values: 8 3 5 7
pointers: slow=0 fast=0
---
values: 8 3 5 7
pointers: slow=1 fast=2
---
values: 8 3 5 7
pointers: slow=2 fast=4
highlight: 2
caption: fast ran past the end: slow is on 5, the second central node
```

The loop condition `while fast and fast.next` covers both endings: `fast.next` is `None` when
`fast` is on the last node (odd length), and `fast` itself is `None` when it stepped past the end
(even length).

## The solution

```solution
```

**Why it works.** The loop runs `k` times, where `k` is the smallest number with `2k >= n - 1`.
For `n = 2m + 1` that is `k = m`; for `n = 2m` it is also `k = m`. Either way `slow` stops at
index `m = n // 2`, which is the middle (odd `n`) or the second central node (even `n`).

## Complexity

- **Time: O(n).** `fast` crosses the list once, about `n / 2` steps of two nodes each.
- **Space: O(1).** Two pointers.

"One pass" isn't fewer steps than counting: the two pointers together still visit about `1.5n`
nodes, as many as counting (`n`) then walking (`n / 2`). The gain is a single loop, which matters
when the list is a stream you can only read once, and the fact that the technique generalizes.

## Pitfalls and variations

- **The first middle instead of the second.** `while fast.next and fast.next.next` stops one step
  earlier on even lengths, giving the **first** central node (3 in Example 2). That variant is
  what you want for splitting a list into halves where the first is not shorter, as in
  [Sort List](#/algo/problem/a157_sort_list) and [Reorder List](#/algo/problem/a40_reorder_list).
  Know both and test them on `n = 2` and `n = 4`.
- **Checking only `fast.next`.** On an even length, `fast` becomes `None` and `fast.next` raises.
  Check `fast` first.
- **Returning `slow.val`.** The problem wants the node; the tests would show a number instead of
  a list.
- **Delete the middle** instead of returning it: start `slow` one node behind so it stops before
  the middle. See [Delete the Middle Node of a Linked List](#/algo/problem/a158_delete_the_middle_node_of_a_linked_list).
- **Floyd's cycle detection** uses the same two speeds: in a list with a loop, `fast` never
  reaches an end and eventually lands on `slow`.
- **Palindrome Linked List** finds the middle this way, reverses the second half and compares:
  [Palindrome Linked List](#/algo/problem/a162_palindrome_linked_list).
