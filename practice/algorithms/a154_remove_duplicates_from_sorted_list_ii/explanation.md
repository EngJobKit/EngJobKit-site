## Understand the problem

Values that appear once stay; values that appear two or more times disappear completely.

| `head` | Result | What it tests |
|---|---|---|
| `[1, 2, 2, 3, 4, 4, 4, 5]` | `[1, 3, 5]` | runs of 2 and 3 in the middle |
| `[7, 7, 7, 8, 9]` | `[8, 9]` | the head is deleted |
| `[1, 2, 3, 3]` | `[1, 2]` | a run at the end: the new last node must point at `None` |
| `[1, 1, 2, 2, 3, 4, 4]` | `[3]` | runs back to back |
| `[2, 2]`, `[6, 6, 6, 6, 6]` | `[]` | everything is deleted |
| `[]`, `[4]`, `[1, 2, 3, 4]` | unchanged | nothing to delete |

This differs from the easier version of the problem, which keeps one copy of each value
(`[1, 2, 2, 3]` becomes `[1, 2, 3]`). There, a node can be judged by comparing it with its
neighbour and deleting the second copy. Here the *first* copy must go too, so by the time you
know a value repeats, you have already walked past a node that has to be deleted, and you need
the node before it.

## Brute force

**Count, then filter.** Count each value with a hash map in one pass, then relink the list in a
second pass, keeping only nodes whose count is 1. O(n) time but O(n) extra space, and it never
uses the fact that the list is sorted. The tests can't tell it apart by time, but an interviewer
will ask for O(1) space, which sortedness makes possible.

**Delete by value, repeatedly.** Find a value that repeats, delete every node holding it by
walking from the head, and start over. Each deletion walks the whole list, and there can be
n / 2 repeated values: **O(n²)**. On 20,000 nodes made of pairs that's about 100 million steps,
and the large hidden tests reject it.

## The key insight: sorted means runs

In a sorted list, all copies of a value are adjacent. So the list is a sequence of runs, and a
node survives exactly when its run has length 1. Standing at the first node of a run, one
comparison decides it: if `cur.next.val == cur.val`, the run is longer than one.

Build the result as you go with two pointers:

- `tail`: the last node known to survive. It starts at a **dummy** node in front of `head`,
  because the head may be deleted
  ([dummy heads](#/algo/learn/patterns/dummy-heads-and-merging)).
- `cur`: the first node of the next run.

If `cur` starts a run of one, it survives: move `tail` to it. If it starts a longer run, walk
`cur` past the whole run and set `tail.next = cur`, which unlinks every node of the run at once.
Example 1 (D is the dummy):

```linkedlist
values: D 1 2 2 3 4 4 4 5
pointers: tail=0 cur=1
dim: 0
caption: 1's next is 2, a different value: 1 survives
---
values: D 1 2 2 3 4 4 4 5
pointers: tail=1 cur=2
dim: 0
caption: tail moves to 1. cur's next is also 2: a run to delete
---
values: D 1 2 2 3 4 4 4 5
pointers: tail=1 cur=4
dim: 0 2 3
caption: cur skips past both 2s; tail.next = cur unlinks them
---
values: D 1 3 4 4 4 5
pointers: tail=2 cur=3
dim: 0
caption: 3 survives, so tail moves to it; cur reaches the run of 4s
---
values: D 1 3 4 4 4 5
pointers: tail=2 cur=6
dim: 0 3..5
caption: cur skips three 4s; tail.next = cur. Then 5 survives
---
values: D 1 3 5
pointers: tail=3
dim: 0
caption: cur is None: return dummy.next, which is [1, 3, 5]
```

The one subtle rule: **after deleting a run, `tail` doesn't move.** The node after the run may
start another run of duplicates (`[1, 1, 2, 2, 3]`), so it isn't known to survive yet. The next
round looks at it and either keeps it (moving `tail`) or deletes its run too (setting
`tail.next` again). This also makes runs at the end work: when the last run is deleted, `cur` is
`None`, and `tail.next = None` ends the list.

This is the same-direction form of [two pointers](#/algo/learn/patterns/two-pointers):
`cur` reads ahead, `tail` marks the end of what has been kept, like a write index in an array.

## The solution

```solution
```

**Why it works.** At the top of each loop, the list from `dummy` to `tail` holds exactly the
surviving nodes among those before `cur`, in order, and `cur` is the first node of a run (the
node before it has a different value, or there is none). Each iteration processes one whole
run: a run of one is appended by moving `tail`; a longer run is skipped, and `tail.next = cur`
detaches it. When `cur` is `None`, every run has been processed and `tail.next` is `None`
(either it was the list's last node, or it was set to `cur` after the final deleted run).

What to watch for:

- **Check `cur.next` before reading `cur.next.val`**: the last node has no next.
- **The inner loop checks `cur` too** (`while cur and cur.val == val`), because a run can end the
  list.
- **Return `dummy.next`.** `head` may have been deleted.

## Complexity

- **Time: O(n).** `cur` moves forward on every step, inside the inner loop or out of it, so
  each node is visited once.
- **Space: O(1).** The dummy node and two pointers.

## Pitfalls and variations

- **Moving `tail` onto the node after a deleted run.** `[1, 1, 2, 2, 3]` would then keep a 2.
- **Never resetting `tail.next`** when the list ends in a run: `[1, 2, 3, 3]` would keep the 3s
  attached after 2.
- **Comparing with the previous node** instead of the next: it finds the *second* copy, too late
  to delete the first one without extra bookkeeping.
- **Keep one copy of each value** (Remove Duplicates from Sorted List): even simpler, `if
  cur.next.val == cur.val: cur.next = cur.next.next`, with no dummy needed, because the head
  always survives.
- **An unsorted list:** runs no longer exist, so count values with a hash map first, then filter
  in a second pass (the brute force above is the answer there).
- **Keep at most two copies** (Remove Duplicates from Sorted Array II): the same runs, keeping
  `min(run length, 2)` nodes of each.
