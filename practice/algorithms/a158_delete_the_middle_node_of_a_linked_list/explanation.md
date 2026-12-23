## Understand the problem

The middle of `n` nodes is index `⌊n / 2⌋`. For odd `n` that is the true center; for even `n` it
is the second of the two central nodes:

```linkedlist
values: 2 9 4 7 1
highlight: 2
caption: n = 5: index 2 (value 4) is the middle
---
values: 6 3 8 5
highlight: 2
caption: n = 4: index 2 (value 8), the second of the central pair 3 and 8
```

As always with singly linked lists, a node can't remove itself: we need the node **before** the
middle and set `before.next = before.next.next`.

Cases to settle first:

- **One node.** It is the middle, the result is empty, and there is no node before it.
- **Two nodes.** The middle is index 1, so the second node goes and the head stays.
- **Repeated values.** `[5, 1, 5, 1, 5]` loses the 5 at index 2. Delete by position, never by
  value.

## Brute force: count, then walk

Two passes: count the nodes, then walk `⌊n / 2⌋ - 1` steps from the head to the node before the
middle and unlink. A one-node list is a special case (return `None`).

**O(n) time, O(1) space.** That is already optimal in big O, so the tests can't tell it from the
one-pass version and don't try. The interviewer's follow-up is still "can you do it in one pass?",
and the technique behind it, fast and slow pointers, is the point of the question. (Copying the
nodes into an array and indexing `nodes[n // 2 - 1]` also works, but costs O(n) space.)

## The key insight: slow and fast pointers, one node apart at the start

If `fast` moves two nodes for every one that `slow` moves, then when `fast` reaches the end,
`slow` has covered half the distance. That finds the middle in a single pass. See
[fast and slow pointers](#/algo/learn/patterns/fast-and-slow-pointers).

We don't want the middle, though; we want the node **before** it. So start `slow` one node behind:
on a **dummy** node placed in front of the head, while `fast` starts on the head. Loop while
`fast` can take two more steps. Example 1, `n = 5` (`D` is the dummy):

```linkedlist
values: D 2 9 4 7 1
pointers: slow=0 fast=1
dim: 0
caption: start: slow on the dummy, fast on the head
---
values: D 2 9 4 7 1
pointers: slow=1 fast=3
dim: 0
---
values: D 2 9 4 7 1
pointers: slow=2 fast=5
dim: 0
highlight: 3
caption: fast.next is None: stop. slow is just before the middle, 4
---
values: D 2 9 7 1
dim: 0
caption: slow.next = slow.next.next skips 4; return dummy.next
```

For an even length, `fast` falls off the end instead. Example 2, `n = 4`:

```linkedlist
values: D 6 3 8 5
pointers: slow=0 fast=1
dim: 0
---
values: D 6 3 8 5
pointers: slow=1 fast=3
dim: 0
---
values: D 6 3 8 5
pointers: slow=2 fast=5
dim: 0
highlight: 3
caption: fast is None: stop. slow (3) is before the middle, 8
```

And for one node, `fast.next` is `None` straight away: `slow` stays on the dummy, which is exactly
the node before the head, and `dummy.next = None` empties the list. No special case.

## The solution

```solution
```

**Why it works.** After `k` rounds, `fast` is at index `2k` and `slow` at index `k - 1` (the dummy
counts as index -1). The loop stops at the first `k` where `fast` is `None` or the last node,
that is where `2k >= n - 1`. For `n = 2m + 1` that is `k = m`; for `n = 2m` it is also `k = m`.
Either way `slow` is at index `m - 1 = ⌊n / 2⌋ - 1`, the node before the middle.

**Watch for** returning `head` instead of `dummy.next`. They differ only for a one-node list,
where `head` is the deleted node, so the tests catch it only there.

## Complexity

- **Time: O(n).** `fast` walks the list once; `slow` makes half as many moves.
- **Space: O(1).** Two pointers and a dummy node.

As with [Remove Nth Node From End of List](#/algo/problem/a41_remove_nth_node_from_end_of_list),
"one pass" doesn't mean fewer steps: the two pointers together take about `1.5n` steps, the same as
counting (`n`) and then walking (`n / 2`). Say so if asked which version is faster.

## Pitfalls and variations

- **Stopping on the middle itself.** With `slow` and `fast` both starting at the head, `slow`
  lands on the middle, and a singly linked list can't step back. Either start `slow` one behind,
  as here, or keep a `prev` pointer that trails it.
- **The wrong middle for even lengths.** Some problems want the first of the two central nodes.
  Starting `fast` one node further ahead (at `head.next`) picks that one for even lengths and
  changes nothing for odd ones. Check with `n = 2` and `n = 4` against the table in the statement.
- **Freeing memory.** In C++, unlinking doesn't free the node. Say who owns it: here the caller
  built the list, so leave it alone.
- **Return the middle instead of deleting it:** [Middle of the Linked List](#/algo/problem/a161_middle_of_the_linked_list),
  the same loop with both pointers starting at the head.
- **Delete a node given only that node** (no head): copy the next node's value into it and unlink
  the next node instead. It works for any node but the last, and it's a trick question about what
  "deleting a node" means.
- **Remove the n-th node from the end** uses a fixed gap instead of different speeds:
  [Remove Nth Node From End of List](#/algo/problem/a41_remove_nth_node_from_end_of_list).
