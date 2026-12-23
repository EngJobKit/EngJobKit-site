## Understand the problem

Only the stretch from position `left` to position `right` is reversed; the nodes on either side
stay put. Positions start at 1.

| `head` | `left`, `right` | Result | What it tests |
|---|---|---|---|
| `[10, 20, 30, 40, 50, 60]` | 2, 5 | `[10, 50, 40, 30, 20, 60]` | a stretch in the middle |
| `[3, 1, 4]` | 1, 3 | `[4, 1, 3]` | the whole list: the head changes |
| `[1, 2, 3, 4, 5]` | 1, 3 | `[3, 2, 1, 4, 5]` | a prefix: the head changes |
| `[1, 2, 3, 4, 5]` | 3, 5 | `[1, 2, 5, 4, 3]` | a suffix: the stretch ends at `None` |
| `[1, 2, 3, 4]` | 3, 3 | `[1, 2, 3, 4]` | a stretch of one node: nothing moves |

Whenever `left = 1` the node at position `right` becomes the head, which is why the method
returns one.

## Brute force

**Copy the values out**, reverse the slice `values[left - 1 : right]` and write them back: O(n)
time but O(n) space, and it swaps values, which the problem forbids.

**Swap values pairwise** from both ends of the stretch inward, finding the nodes at positions
`i` and `j` by walking from the head each time. O(1) space, but each walk is O(n) and there are
`(right - left) / 2` swaps: **O(n²)** for a long stretch. With 25,000 nodes that is hundreds of
millions of steps, and the large hidden tests reject it. It also still swaps values.

## The key insight: reverse the stretch, then stitch two links

Cut the list into three parts: the nodes before the stretch, the stretch, and the nodes after
it. Reversing the stretch is the loop from
[Reverse Linked List](#/algo/problem/a148_reverse_linked_list), run for exactly
`right - left + 1` nodes. Afterwards two links point the wrong way, and fixing them needs two
nodes saved *before* the reversal:

- `before`: the node at position `left - 1`. When `left = 1` there is none, so start from a
  **dummy** node in front of `head`, which counts as position 0
  ([dummy heads](#/algo/learn/patterns/dummy-heads-and-merging)).
- `first`: the node at position `left`, which ends up as the stretch's last node.

Example 1, with D as the dummy. One step from the dummy reaches `before`:

```linkedlist
values: D 10 20 30 40 50 60
pointers: before=1 first=2
dim: 0
highlight: 2..5
caption: before is at position left - 1 = 1; first is at position 2
```

Reversing the 4 nodes of the stretch with the usual `prev`/`cur` loop leaves `prev` on 50, the
stretch's new first node, and `cur` on 60, the first node after it. When the loop ends, the
three parts look like this:

```mermaid
flowchart LR
  B(("#nbsp;10#nbsp;")):::accent --> F(("#nbsp;20#nbsp;"))
  F --> N([None]):::muted
  P(("#nbsp;50#nbsp;")):::warn --> Q(("#nbsp;40#nbsp;")) --> R(("#nbsp;30#nbsp;")) --> F
  C(("#nbsp;60#nbsp;")):::warn
  pv[prev]:::muted -.-> P
  cu[cur]:::muted -.-> C
```

10 still points at 20, and 20 (now the stretch's tail) points at `None` because the reversal
started `prev` at `None`. Two assignments stitch it back together:

```linkedlist
values: D 10 50 40 30 20 60
pointers: before=1 first=5
dim: 0
highlight: 2..5
caption: before.next = prev (50) and first.next = cur (60); return dummy.next
```

The walk to `before` and the reversal together touch each node up to position `right` once, so
this is already the one-pass solution the follow-up asks for.

## The solution

```solution
```

**Why it works.** After `left - 1` steps from the dummy (position 0), `before` is at position
`left - 1`. The loop reverses exactly the nodes at positions `left` to `right` and stops with
`cur` on position `right + 1` (or `None` when `right = n`). The reversed stretch runs from
`prev` to `first`, so linking `before → prev` and `first → cur` puts it back between its
neighbours. When `left = 1`, `before` is the dummy and `dummy.next` becomes the new head.

What to watch for:

- **Save `first` before reversing.** After the loop, `before.next` still points at it, but only
  until you overwrite `before.next`. Read it into a variable first.
- **Count the steps.** `left - 1` steps from the dummy, and `right - left + 1` nodes in the
  reversal. One too many in either loop reverses the wrong stretch; checking `[1, 2]` with
  `left = 1, right = 2` and `left = right = 2` catches it.

## Another one-pass way: move nodes to the front

Keep `before` and `first` fixed, and `right - left` times, take the node right after `first`
and move it to the front of the stretch (right after `before`). `first` drifts towards the end
of the stretch as nodes jump in front of it:

```linkedlist
values: 10 20 30 40 50 60
pointers: before=0 first=1
highlight: 2
caption: start: 30, the node after first, moves to the front
---
values: 10 30 20 40 50 60
pointers: before=0 first=2
highlight: 3
caption: now 40 moves to the front
---
values: 10 40 30 20 50 60
pointers: before=0 first=3
highlight: 4
caption: now 50
---
values: 10 50 40 30 20 60
pointers: before=0 first=4
caption: done after right - left = 3 moves
```

```python
def reverseBetween(self, head: ListNode | None, left: int, right: int) -> ListNode | None:
    dummy = ListNode(0, head)
    before = dummy
    for _ in range(left - 1):
        before = before.next
    first = before.next
    for _ in range(right - left):
        mover = first.next  # the node to move to the front
        first.next = mover.next  # unlink it
        mover.next = before.next  # it goes in front of the current front
        before.next = mover
    return dummy.next
```

The same O(n) time and O(1) space. It needs no stitching at the end, because the list is
whole after every move, which some people find easier to get right under pressure.

## Complexity

- **Time: O(n).** At most `right` steps: `left - 1` to reach `before` and `right - left + 1`
  in the reversal. Nothing after position `right + 1` is touched.
- **Space: O(1).** A dummy node and a few pointers.

## Pitfalls and variations

- **No dummy node.** With `left = 1` there is no `before`, so code without a dummy needs a
  special case and must return `prev` instead of `head`.
- **Returning `head`.** When `left = 1`, `head` is now inside the list (or at its end), so
  return `dummy.next`.
- **Forgetting `first.next = cur`.** The stretch's last node keeps `next = None` and the rest of
  the list is lost.
- **Reverse the whole list:** `left = 1, right = n` is plain Reverse Linked List.
- **Reverse every block of k nodes:** [Reverse Nodes in k-Group](#/algo/problem/a152_reverse_nodes_in_k_group)
  repeats this stitch for each block, with a completeness check first.
- **Positions given from the end:** convert them with the length, or find the stretch with two
  pointers a fixed gap apart, as in
  [Remove Nth Node From End of List](#/algo/problem/a41_remove_nth_node_from_end_of_list).
