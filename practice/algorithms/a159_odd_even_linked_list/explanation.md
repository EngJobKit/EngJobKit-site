## Understand the problem

Number the nodes 1, 2, 3, ... from the head. Put every odd-numbered node first and every
even-numbered node after them, each group in its original order:

| Input | Output |
|---|---|
| `[10, 20, 30, 40, 50]` | `[10, 30, 50, 20, 40]` |
| `[4, 8, 1, 6, 2, 7]` | `[4, 1, 2, 8, 6, 7]` |
| `[9, 3]`, `[5]`, `[]` | unchanged |

The trap is in Example 2: the grouping is by **position**, not by whether the value is odd. 4 is
an even number at position 1, so it leads the odd group.

The constraints rule out the easy way: O(1) extra space means no arrays of nodes or values, and
O(n) time means one or two passes.

## Brute force

**Copy into arrays.** Walk the list, appending nodes to `odds` or `evens` by position, then relink
them in the order `odds + evens`. O(n) time but **O(n) space**.

**Move each even node to the end.** Detach the node after each odd node and append it at the tail.
That is O(1) space, and with a pointer to the tail it is even O(n). But if you find the tail by
walking to it each time, each of the n/2 moves walks about n/2 nodes: **O(n²) time**, about 100
million steps for 20,000 nodes. The hidden tests of that size reject it.

## The key insight: unzip the list into two lists

The odd and even nodes alternate like the teeth of a zipper. Pull them apart into two lists, then
put the even list after the odd one. Two tail pointers do it in place:

- `odd` is the last node of the odd list so far, starting at the head.
- `even` is the last node of the even list so far, starting at `head.next`. Save that first even
  node as `even_head`; the odd list will point at it at the end.

Because the groups alternate, each tail's next node sits right after the other tail. One round:

```python
odd.next = even.next  # the next odd node comes right after the even tail
odd = odd.next
even.next = odd.next  # the next even node comes right after the new odd tail
even = even.next
```

Example 1, with the odd list highlighted as it grows:

```linkedlist
values: 10 20 30 40 50
pointers: odd=0 even=1
highlight: 0
caption: start: odd on 10, even on 20 (even_head = 20)
---
label: odd
values: 10 30
highlight: 0 1
---
label: even
values: 20 40
caption: one round: 10 now links to 30, and 20 to 40
---
label: odd
values: 10 30 50
highlight: 0 1 2
---
label: even
values: 20 40
caption: second round: 30 links to 50, and 40 to None. even is None: stop
---
values: 10 30 50 20 40
highlight: 0 1 2
caption: odd.next = even_head joins the lists
```

**When to stop.** `even` is always the later of the two tails, so it decides. If `even` is `None`
(odd length) or `even.next` is `None` (even length), there is no further odd node to move, and the
loop ends with `odd` on the last odd node.

**The end of the list.** The even list needs no extra cut. With an even length, its tail is the
list's original last node, whose `next` is already `None`. With an odd length, the last round's
`even.next = odd.next` read the `next` of the original last node, which is `None`.

## The solution

```solution
```

**Why it works.** At the top of each round, `odd` and `even` are the last nodes of the two groups
built so far, and `even.next` is the first node not yet placed (it is odd-positioned, since the
nodes alternate). The round appends it to the odd list and the node after it to the even list,
keeping both in their original order. When nothing is left, joining the odd list's tail to
`even_head` gives every odd node, then every even node.

**Watch for** the empty list (`head.next` would fail) and for keeping `even_head`: once the loop
has moved `even` forward, nothing else remembers where the even list starts.

## Complexity

- **Time: O(n).** Each round places two nodes with a constant number of pointer changes.
- **Space: O(1).** Three pointers. The nodes are relinked, not copied.

## Pitfalls and variations

- **Grouping by value.** Writing `if node.val % 2` sorts by parity, which is a different problem.
  Example 2 and the "opposite parity" hidden test catch it.
- **Loop condition on the wrong pointer.** `while odd.next` also runs a round when `even` is the
  last node: `odd` becomes `None`, and `odd.next` fails. On `[1, 2]` it crashes at once. Test
  lengths 0 to 5 by hand.
- **Losing `even_head`.** Saving it after the loop is too late.
- **Same shape, different rule:** [Partition List](#/algo/problem/a156_partition_list) also splits
  the nodes into two lists and joins them, but chooses the list by value, using two dummy heads.
- **Follow-up: split into k groups by position** (node i goes to group i mod k). Use k dummy heads
  and k tails, append each node to its group's tail, then join the groups in order. With k = 2
  that is this problem.
- **The reverse operation** (weave two lists together alternately) is the last step of
  [Reorder List](#/algo/problem/a40_reorder_list).

More on rewiring lists in place: [linked list techniques](#/algo/learn/patterns/linked-list-techniques).
