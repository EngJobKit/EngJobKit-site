## Understand the problem

One rotation to the right takes the last node and puts it at the front. Rotating
`[10, 20, 30, 40, 50]` once gives `[50, 10, 20, 30, 40]`, and twice gives
`[40, 50, 10, 20, 30]`.

The question to ask before anything else is how large `k` can be
([clarify and work examples](#/algo/learn/approach/clarify-and-work-examples)). Here it's up to
two billion, while the list has at most 30,000 nodes. Rotating a list of n nodes n times brings
every node back to where it started:

| `head` | `k` | Same as `k` = | Result |
|---|---|---|---|
| `[10, 20, 30, 40, 50]` | 2 | 2 | `[40, 50, 10, 20, 30]` |
| `[6, 7, 8]` | 7 | 1 | `[8, 6, 7]` |
| `[1, 2, 3, 4]` | 4 | 0 | `[1, 2, 3, 4]` |
| `[1, 2, 3]` | 2,000,000,000 | 2 | `[2, 3, 1]` |
| `[9]` | anything | 0 | `[9]` |
| `[]` | anything | none | `[]` |

So only `k mod n` matters. The empty list needs care: `k % 0` raises an error, so it has to be
handled before the division.

## Brute force

Rotate one place at a time: walk to the second-to-last node, detach the last node, and put it
in front of the head. Each rotation is O(n), so k rotations cost **O(n · k)**. With
`k = 2 × 10^9` that will never finish, whatever the length.

Reducing `k` mod n first fixes the huge-k case, but the rotations themselves are still
**O(n²)** in the worst case: on 25,000 nodes with `k mod n` around 12,000, that's about 300
million steps. The large hidden tests reject it.

## The key insight: a rotation is one cut

Look at the result for `k = 2`: `[40, 50, 10, 20, 30]` is the last two nodes followed by the
first three, each piece in its original order. So rotating by `k` (once `k < n`) is: cut the
list before its last `k` nodes, and swap the two pieces. In a linked list, swapping two pieces
costs three pointer changes, no matter how long they are.

Picture the list closed into a ring by joining its tail to its head. Rotating the list is just
choosing where to cut the ring open:

```linkedlist
values: 10 20 30 40 50
pointers: head=0 tail=4
caption: one pass: n = 5 and tail is the last node. k mod n = 2
---
values: 10 20 30 40 50
cycle: 0
pointers: new_tail=2
caption: join tail to head; walk n - k - 1 = 2 steps from head to new_tail
---
values: 40 50 10 20 30
pointers: new_head=0 new_tail=4
caption: cut after new_tail: new_head = new_tail.next starts the list
```

The steps:

**Step 1.** Walk the list once to get its length `n` and its last node `tail`.

**Step 2.** Set `k %= n`. If `k` is 0, the list is unchanged: return `head`.

**Step 3.** The new tail is node number `n - k` (counting from 1), which is `n - k - 1` steps
from `head`. The new head is the node after it.

**Step 4.** Relink: `tail.next = head` and `new_tail.next = None`. Return the new head.

Order doesn't matter much here, as long as `new_head` is read before `new_tail.next` is cleared.

## The solution

```solution
```

**Why it works.** After step 2, `1 <= k < n`, so the new tail is a real node and is not the old
tail: position `n - k` is between 1 and `n - 1`. The nodes after it, the last `k`, keep their
links, and the old tail now leads into the old head, so the list reads: the last `k` nodes, then
the first `n - k`, ending at the new tail, whose `next` is now `None`. That is exactly the list
rotated right by `k`.

What to watch for:

- **The empty list.** Return before computing `k % n`, which would divide by zero.
- **`k mod n == 0`.** Return the head as it is. Running the relinking with `k = 0` would make
  the new tail the old tail and the "new head" `None`.
- **The cut.** Without `new_tail.next = None`, the list is a ring with no end (the test runner
  reports a cycle).

## Complexity

- **Time: O(n).** One full pass for the length, then at most n - 1 steps to the new tail. `k`
  doesn't appear: the mod made it irrelevant.
- **Space: O(1).** A few pointers and a counter.

## Pitfalls and variations

- **Looping `k` times.** Even an O(1) step per rotation is two billion steps. Always reduce
  `k` first.
- **Off by one on the new tail.** It is `n - k - 1` steps from `head` (or `n - k` steps from a
  dummy node in front of it). Check with `k = 1` (the new tail is the second-to-last node) and
  `k = n - 1` (the new tail is the head).
- **Two pointers instead of counting to the new tail.** After reducing `k`, move a `fast`
  pointer `k` nodes ahead, then move `fast` and `slow` together until `fast` is on the last
  node: `slow` is then the new tail. That's the fixed gap from
  [Remove Nth Node From End of List](#/algo/problem/a41_remove_nth_node_from_end_of_list). It
  doesn't save the length pass, because `k mod n` needs `n`.
- **Rotate left by k:** that's rotating right by `n - (k mod n)`.
- **Rotate an array in place:** there's no cheap cut in an array, but three reversals do it in
  O(n) time and O(1) space: reverse the whole array, then reverse the first `k` elements and the
  remaining `n - k` separately.

The pieces are standard [linked list techniques](#/algo/learn/patterns/linked-list-techniques):
a counting pass, a walk to a position, and relinking a few pointers.
