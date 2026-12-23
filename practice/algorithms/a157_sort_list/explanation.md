## Understand the problem

Sort the list by relinking its nodes, and return the new head (the smallest node, which is rarely
the old head).

```linkedlist
values: 3 -1 4 1 5
caption: input
---
values: -1 1 3 4 5
caption: output: the same nodes in ascending order
```

Edge cases: the empty list and a single node (already sorted), duplicates (`[2, 2, 1]`), and input
that is already sorted or sorted backwards, which are the worst cases for some sorts.

The real question is which sort to use. The array favourites lean on **random access**: quicksort
and heapsort jump to arbitrary indices, and binary insertion needs a middle element in O(1). A
linked list can only walk forwards. Merge sort is the one O(n log n) sort that never needs more
than that.

## Brute force

**Copy, sort, write back.** Read the values into a Python list, call `sorted`, and write them back
into the nodes in order. O(n log n) time and short, but **O(n) extra space** for the copy. It's a
fine thing to say first; the interviewer will then ask you to sort the nodes themselves. (The tests
can't measure memory, so this passes them. The follow-up exists to rule it out.)

**Insertion sort on the list.** Take the nodes one at a time and walk a growing sorted list from
its start to find where each one goes. O(1) extra space, but each insertion walks up to the whole
sorted part, so **O(n²) time**: about 100 million steps for 20,000 random nodes. The hidden tests of
that size reject it.

## The key insight: merge sort suits linked lists

Merge sort has two steps, and both are natural on a linked list:

- **Split** the list in half. Slow and fast pointers find the middle in one pass, and
  `middle.next = None` cuts it in two. See
  [fast and slow pointers](#/algo/learn/patterns/fast-and-slow-pointers).
- **Merge** two sorted lists. Compare the two front nodes and append the smaller to the output.
  On an array, merging needs an O(n) buffer; on a list it only relinks nodes, in O(1) extra space.

Sort each half recursively, then merge. The recursion stops at lists of zero or one node. Each box
below shows a sublist as it is split off (top line) and as it comes back sorted (bottom line):

```mermaid
flowchart TD
  A["3, -1, 4, 1, 5<br/>sorted: -1, 1, 3, 4, 5"]:::accent --> B["3, -1, 4<br/>sorted: -1, 3, 4"]
  A --> C["1, 5<br/>sorted: 1, 5"]
  B --> D["3, -1<br/>sorted: -1, 3"]
  B --> E["4"]:::muted
  D --> F["3"]:::muted
  D --> G["(-1)"]:::muted
  C --> H["1"]:::muted
  C --> I["5"]:::muted
```

Grey boxes are single nodes, already sorted. The last merge, of `-1, 3, 4` and `1, 5`, runs like
this (`D` is the output's dummy node):

```linkedlist
label: a
values: -1 3 4
pointers: a=0
---
label: b
values: 1 5
pointers: b=0
caption: -1 < 1, so -1 goes first
---
label: out
values: D -1 1 3
pointers: tail=3
dim: 0
caption: then 1 from b, then 3 from a; next 4 from a beats 5 from b
---
label: out
values: D -1 1 3 4 5
dim: 0
caption: a ran out: tail.next = b attaches the rest (5) in one step
```

## The solution

```solution
```

**Why it works.** By induction on the length: a list of zero or one node is sorted, and if the two
recursive calls return sorted halves, merging them gives a sorted list of all the nodes, since the
merge always takes the smallest remaining front.

**What to watch for.**

- **Split on the left middle.** The loop `while fast.next and fast.next.next` stops `slow` on the
  first of the two middle nodes. With the other common loop, `while fast and fast.next`, a
  two-node list splits into two nodes and zero, and the recursion never ends.
- **Cut before recursing.** Without `middle.next = None` the first half still runs into the
  second, and the "halves" are not halves.
- **`<=` in the merge** takes from the first list on ties, which makes the sort stable (equal
  values keep their order). Integers don't care, but say it: it matters when sorting records.

## Complexity

- **Time: O(n log n).** The list halves at each level of recursion, so there are about log₂ n
  levels. Each level splits and merges every node once, which is O(n) per level.
- **Space: O(log n)** for the recursion stack, one frame per level. The merge is a loop and the
  nodes are reused, so nothing else grows with n. See
  [divide and conquer](#/algo/learn/complexity/divide-and-conquer) for the recurrence.

## Follow-up: O(1) space, bottom-up

The O(log n) stack is the only thing between this solution and the follow-up. Bottom-up merge sort
removes it: no recursion, just rounds. In round one, merge neighbouring runs of length 1 into
sorted runs of 2; then runs of 2 into runs of 4; and so on, doubling until one run covers the list.

```linkedlist
values: 3 -1 4 1 5
caption: every single node is a sorted run of length 1
---
values: -1 3 1 4 5
highlight: 0 1 4
caption: after the size-1 round: runs (-1 3) (1 4) (5)
---
values: -1 1 3 4 5
highlight: 0..3
caption: after the size-2 round: runs (-1 1 3 4) (5)
---
values: -1 1 3 4 5
caption: after the size-4 round: one run, sorted
```

Each round walks the list once: cut off a run of `size` nodes, cut off the next one, merge the two
onto the end of the output, and repeat.

```python
def sort_list_bottom_up(head: ListNode | None) -> ListNode | None:
    length, node = 0, head
    while node:
        length, node = length + 1, node.next

    dummy = ListNode(0, head)
    size = 1
    while size < length:
        tail, rest = dummy, dummy.next  # tail: the end of this round's output
        while rest:
            left = rest
            right = cut_after(left, size)  # left is now at most `size` nodes
            rest = cut_after(right, size)  # so is right; rest is what follows
            tail.next = merge(left, right)  # the same merge as in the solution
            while tail.next:  # move tail to the end of the merged run
                tail = tail.next
        size *= 2
    return dummy.next


def cut_after(head: ListNode | None, size: int) -> ListNode | None:
    """Cut the list after `size` nodes; return the part that followed (None if none)."""
    for _ in range(size - 1):
        if head is None:
            break
        head = head.next
    if head is None:
        return None
    rest, head.next = head.next, None
    return rest
```

Still O(n log n) time (log n rounds of O(n) each), and now **O(1) extra space**. It is fiddlier to
write under pressure, so a good plan in an interview is: code the top-down version, explain where
its O(log n) space comes from, then describe or code the bottom-up one if asked.

## Pitfalls and variations

- **A recursive merge.** `merge(a, b)` written recursively is short, but it recurses once per node:
  20,000 frames for the large tests. In Java and C++ here (a few thousand frames at most) that
  overflows the stack. Merge with a loop.
- **Quicksort on a list** works with a stable three-way partition (see
  [Partition List](#/algo/problem/a156_partition_list)), but a bad pivot, such as the head of a
  sorted list, makes it O(n²). Merge sort has no bad inputs.
- **Insertion Sort List** is the O(n²) approach above, asked on its own. Speed it up on nearly
  sorted input by checking the sorted part's tail first.
- **Merge two sorted lists** is this solution's helper on its own, and
  [Merge k Sorted Lists](#/algo/problem/a42_merge_k_sorted_lists) merges many with a heap.
- More on how the common sorts compare: [sorting algorithms](#/algo/learn/data-structures/sorting-algorithms).
