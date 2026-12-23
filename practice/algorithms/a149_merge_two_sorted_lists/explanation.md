## Understand the problem

Both inputs are sorted, and the output must hold every node of both, in sorted order. With
`list1 = [2, 5, 9]` and `list2 = [1, 5, 6, 10]`, the result is `[1, 2, 5, 5, 6, 9, 10]`: seven
nodes, duplicates included.

Cases to check before coding:

| `list1` | `list2` | Result | Why |
|---|---|---|---|
| `[]` | `[3, 4]` | `[3, 4]` | one list empty: return the other |
| `[]` | `[]` | `[]` | return `None` |
| `[1, 2, 3]` | `[7, 8, 9]` | `[1, 2, 3, 7, 8, 9]` | no interleaving at all |
| `[4, 4, 4]` | `[4, 4]` | `[4, 4, 4, 4, 4]` | ties everywhere |

The nodes already exist, so the merge only relinks them: no new nodes, O(1) extra space.

## Brute force

- **Collect and sort.** Copy all values into an array, sort it, and build a new list:
  O((n + m) log(n + m)) time and O(n + m) extra space. It works, but it throws away the fact that
  both lists are sorted, and it builds new nodes.
- **Insert one node at a time.** For each node of `list2`, walk `list1` from its head to the
  right place and splice the node in. Each walk can cover the whole list, so this is
  **O(n · m)**: with 20,000 nodes in each list and `list2` all larger, that's 400 million steps.
  The large hidden tests reject it.

The second idea is close. Its only waste is starting each walk over from the head, when the
right place for the next node of `list2` is never before the place of the previous one.

## The key insight: compare only the two fronts

The smallest node not yet merged is always at the front of one of the two lists: each list is
sorted, so its front is its smallest remaining node. So keep a pointer at each front, compare
the two, move the smaller node to the end of the output, and advance that pointer. Each
comparison places one node for good, which makes it the
[one pointer per sequence](#/algo/learn/patterns/same-direction-and-one-per-sequence)
form of two pointers.

To build the output, start from a **dummy** node and keep a `tail` pointer at its last node.
Appending is `tail.next = node`, then `tail = node`, and it's the same for the first node as for
every other. Here is Example 1 (D is the dummy node, dimmed):

```linkedlist
label: list1
values: 2 5 9
---
label: list2
values: 1 5 6 10
---
label: out
values: D
pointers: tail=0
dim: 0
caption: start: compare the fronts, 2 and 1
---
label: list1
values: 2 5 9
---
label: list2
values: 5 6 10
---
label: out
values: D 1
pointers: tail=1
dim: 0
caption: 1 < 2: take 1 from list2. Now compare 2 and 5
---
label: list1
values: 5 9
---
label: list2
values: 5 6 10
---
label: out
values: D 1 2
pointers: tail=2
dim: 0
caption: take 2 from list1. Now 5 and 5 tie
---
label: list1
values: 9
---
label: list2
values: 6 10
---
label: out
values: D 1 2 5 5 6
pointers: tail=5
dim: 0
caption: ties take list1's 5 first, then list2's 5 and 6 (both < 9)
---
label: list1
values: 9
---
label: list2
values: 10
---
label: out
values: D 1 2 5 5 6 9 10
pointers: tail=6
dim: 0
caption: take 9; list1 is empty, so attach the rest of list2 (10) in one step
```

When one list runs out, there is nothing left to compare. The other list's remaining nodes are
sorted and each is at least as large as everything already merged, so a single
`tail.next = list1 or list2` attaches them all, however many there are.

## The solution

```solution
```

**Why it works.** Every node appended is the smallest node not yet merged, so the output grows
in sorted order. Each node is appended exactly once: either in the loop or as part of the
remainder. The last node of the result is the last node of one of the inputs, so its `next` is
already `None`, and the result ends cleanly.

What to watch for:

- **Return `dummy.next`, not `dummy`**, or the result starts with an extra 0.
- **`<=` versus `<`** gives the same values here, but `<=` keeps equal nodes in their original
  order (list1's first). That property is called a *stable* merge, and merge sort relies on it
  when the nodes carry more than a value.
- **Attaching the remainder** is one assignment, not a loop. Looping over it node by node is
  still correct but does pointless work.

### The recursive version

The merge of two lists is the smaller head followed by the merge of everything else:

```python
def mergeTwoLists(self, list1: ListNode | None, list2: ListNode | None) -> ListNode | None:
    if list1 is None or list2 is None:
        return list1 or list2
    if list1.val <= list2.val:
        list1.next = self.mergeTwoLists(list1.next, list2)
        return list1
    list2.next = self.mergeTwoLists(list1, list2.next)
    return list2
```

It's elegant, but it makes one call per output node, so the call stack holds up to n + m frames:
**O(n + m) space** ([the call stack](#/algo/learn/complexity/the-call-stack)).
In this app Java and C++ recursion stops after a few thousand calls, so the recursive version
fails the large hidden tests there (up to 40,000 nodes); the loop doesn't have that problem.

## Complexity

- **Time: O(n + m).** Each comparison places one node, and the remainder is attached in O(1).
- **Space: O(1).** A dummy node and two pointers; the output reuses the input nodes.

## Pitfalls and variations

- **Losing the remainder.** Ending the loop without `tail.next = list1 or list2` drops the rest
  of the longer list.
- **Forgetting to advance `tail`.** Every append then overwrites the same `next`, and the output
  holds only the last node taken.
- **Merge k sorted lists:** merging them one at a time costs O(N·k). A heap of the k fronts does
  it in O(N log k); see [Merge k Sorted Lists](#/algo/problem/a42_merge_k_sorted_lists).
- **Sort a linked list:** merge sort splits the list at the middle with
  [fast and slow pointers](#/algo/learn/patterns/fast-and-slow-pointers),
  sorts both halves, and joins them with exactly this merge: O(n log n) time.
- **Merge two sorted arrays in place:** when the first array has room at the end, fill it from
  the back, taking the larger of the two last elements each time.

The dummy head is one of the
[linked list techniques](#/algo/learn/patterns/dummy-heads-and-merging)
worth knowing by heart.
