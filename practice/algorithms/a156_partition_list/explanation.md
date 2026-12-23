## Understand the problem

Split the nodes into two groups, values below `x` and values of `x` or more, and put the first
group in front. The word that matters is **stable**: inside each group the nodes keep their
original order. With `x = 4`:

```linkedlist
values: 5 1 8 3 6 2
highlight: 1 3 5
caption: x = 4: the small group is 1, 3, 2 and the large group 5, 8, 6
---
values: 1 3 2 5 8 6
highlight: 0 1 2
caption: small group first; 3 still comes before 2, as in the input
```

Sorting would put 2 before 3, so this is not a sort. It is the partition step of quicksort, but
stable, and on a linked list.

Cases to settle before coding:

- **Values equal to `x`** go to the second group (`[4, 7, 4, 1]` with `x = 4` gives
  `[1, 4, 7, 4]`).
- **One group empty**: every value below `x`, or none. The list comes back unchanged.
- **The head may change**: in Example 1 the new head is 1, the old second node. The method returns
  the new head, so a solution must track it.
- **The empty list** returns `None`.

## Brute force

**Copy the values out.** Collect the small values and the large values into two Python lists,
then write them back into the nodes in that order (or build a new list). O(n) time, but
**O(n) extra space**, and an interviewer will ask you to move the nodes themselves.

**Move nodes in place, the slow way.** Walk the list; each time you meet a small node that isn't
already next to the small block at the front, unlink it and reinsert it at the end of that block.
If you find the end of the block by walking from the head each time, a small node costs as many
steps as there are small nodes before it: **O(n²) time**. One large value followed by 20,000 small
ones takes about 200 million steps, and the hidden tests of that size reject it.

## The key insight: build two lists, then join them

The array version used two output lists. A linked list can do the same with **no copying at all**:
detach each node and append it to one of two new lists, `before` (values below `x`) and `after`
(the rest). Appending a node to a list is O(1) when you keep a pointer to its tail, and because the
nodes are appended in the order they are visited, each group keeps its original order for free.

Each list starts with a **dummy node** (`D` below), a placeholder in front of the first real node,
so the first append looks like every other one. This is the
[dummy head trick](#/algo/learn/patterns/dummy-heads-and-merging). Example 1, `x = 4`:

```linkedlist
label: before
values: D 1
dim: 0
---
label: after
values: D 5
dim: 0
caption: after reading 5 and 1
---
label: before
values: D 1 3
dim: 0
---
label: after
values: D 5 8
dim: 0
caption: after reading 8 and 3
---
label: before
values: D 1 3 2
dim: 0
---
label: after
values: D 5 8 6
dim: 0
caption: after reading 6 and 2: every node has joined one list
```

Then join them: point `before`'s tail at the first real node of `after` (`after_dummy.next`), and
end the result at `after`'s tail.

```linkedlist
values: 1 3 2 5 8 6
highlight: 3 4 5
caption: before_tail.next = after_dummy.next; after_tail.next = None
```

The two steps at the end are where solutions go wrong. **Ending the list** matters because
`after`'s last node still has the `next` it had in the input. In Example 1 that node is 6, and its
`next` is 2, which now sits in the middle of the result: without the cut the list runs
`... 6 → 2 → 5 → 8 → 6 → 2 ...` forever. **Returning `before_dummy.next`** rather than `head`
matters because the old head may have moved to the second group.

## The solution

```solution
```

**Why it works.** Every node is appended to exactly one of the two lists, so no node is lost or
duplicated. A node goes to `before` exactly when its value is below `x`, so after the join every
small value comes first. Within a list, nodes appear in the order they were appended, which is
the order of the input, so the partition is stable.

**Empty groups need nothing special.** If no value is below `x`, `before_tail` is still the dummy,
and `before_tail.next = after_dummy.next` makes the dummy point at the whole `after` list. If every
value is below `x`, `after_dummy.next` is `None`, and `before`'s tail ends the list.

## Complexity

- **Time: O(n).** One pass over the list, O(1) work per node.
- **Space: O(1) extra.** Two dummy nodes and four pointers. The result reuses the input's nodes;
  nothing is copied. (See [space complexity](#/algo/learn/complexity/space-complexity): the
  output doesn't count when it is the input rearranged.)

## Pitfalls and variations

- **The cycle.** Forgetting `after_tail.next = None` leaves the old link in place. Test with
  `[8, 1]`, `x = 5`: 8 still points at 1, and 1 now points at 8.
- **`<=` instead of `<`.** A value equal to `x` belongs to the second group. Example 2 catches it.
- **Swapping values instead of nodes.** Rewriting `val` fields can pass the tests here, but it
  isn't what was asked, and swapping two values at a time is how an unstable partition creeps in.
- **Follow-up: three groups.** Below `x`, equal to `x`, above `x` (the Dutch national flag
  problem on a list) is the same idea with three dummy heads.
- **Follow-up: quicksort on a linked list.** This stable partition is its partition step: pick a
  pivot, split into `before` and `after`, sort each, and join. Merge sort is the more usual way to
  sort a list (see [Sort List](#/algo/problem/a157_sort_list)), because a bad pivot makes
  quicksort quadratic.
- **The same trick** of splitting nodes onto two lists and joining them solves
  [Odd Even Linked List](#/algo/problem/a159_odd_even_linked_list), where the group is decided by
  position instead of value.
- **On an array**, a stable partition in O(1) extra space is much harder (the usual in-place
  partitions are unstable). The linked list makes it easy because moving a node is O(1).
