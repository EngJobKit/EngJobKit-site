## Understand the problem

Cut the list into groups of `k` from the front, reverse each full group, and leave a short
final group alone. With `[1, 2, 3, 4, 5, 6, 7]` and `k = 3`, the groups are `1 2 3`, `4 5 6` and
the leftover `7`, so the result is `[3, 2, 1, 6, 5, 4, 7]`.

| `head` | `k` | Result | Why |
|---|---|---|---|
| `[1, 2, 3, 4, 5, 6, 7]` | 3 | `[3, 2, 1, 6, 5, 4, 7]` | the leftover 7 stays |
| `[10, 20, 30, 40]` | 2 | `[20, 10, 40, 30]` | every node is in a full group |
| `[5, 6, 7]` | 1 | `[5, 6, 7]` | groups of one: nothing changes |
| `[4, 7, 1]` | 3 | `[1, 7, 4]` | one group: the whole list is reversed |
| `[1, 2, 3, 4, 5]` | 4 | `[4, 3, 2, 1, 5]` | one group and a leftover |

The head changes whenever `k > 1` (the first group's last node becomes the head), so the method
returns the new head. The follow-up asks for O(1) extra memory, which rules out copying nodes
into an array and also, strictly, recursion.

## Brute force

**Copy the values out.** Walk the list into an array, reverse each full chunk of `k` in the
array, and write the values back into the nodes. O(n) time, but O(n) extra space, and it swaps
values rather than nodes, which the problem forbids.

**The quadratic trap.** A first in-place attempt often checks "are at least `k` nodes left?" by
counting the whole remaining list before every group. With `k = 2` and 25,000 nodes, that counts
about 12,500 nodes on average for each of 12,500 groups: 156 million steps for what should be a
single pass. The large hidden tests reject it. Looking only `k` nodes ahead answers the same
question.

## The key insight: reverse one group, then stitch both ends

Each group is reversed exactly as in
[Reverse Linked List](#/algo/problem/a148_reverse_linked_list), just stopping after `k` nodes.
What makes this problem hard is the bookkeeping around the group. Name four nodes:

- `before`: the node just before the group. For the first group there is none, so put a
  **dummy** node in front of `head` ([dummy heads](#/algo/learn/patterns/dummy-heads-and-merging)).
- `first`: the group's first node. After reversal it is the group's *last* node.
- `kth`: the group's last node, found by walking `k` steps from `before`. After reversal it is
  the group's *first* node. If the walk runs out of nodes, the group is short: stop.
- `after`: `kth.next`, the first node of the rest of the list.

Here is the first group of Example 1 (D is the dummy):

```linkedlist
values: D 1 2 3 4 5 6 7
pointers: before=0 first=1 kth=3 after=4
dim: 0
highlight: 1..3
caption: walk k = 3 steps from before to find kth; the group is complete
```

Reverse the three nodes with the usual loop, but start `prev` at `after` instead of `None`. The
first node flipped is `first`, and it ends up pointing at `after`: the right-hand side of the
group is reconnected without any extra step. The left-hand side still points at the old first
node, so one assignment fixes it, `before.next = kth`:

```mermaid
flowchart LR
  D["before (D)"]:::muted --> K(("#nbsp;3#nbsp;")):::accent --> M(("#nbsp;2#nbsp;")) --> F(("#nbsp;1#nbsp;")):::accent --> A["after (4)"]:::muted
  A --> R["5 → 6 → 7"]:::muted
```

The reversed group's tail is `first` (node 1), which is the node before the next group, so
`before = first` and repeat:

```linkedlist
values: D 3 2 1 4 5 6 7
pointers: before=3 kth=6
dim: 0
highlight: 4..6
caption: group 2: before is node 1 now; walking 3 steps finds kth = 6
---
values: D 3 2 1 6 5 4 7
pointers: before=6
dim: 0
highlight: 4..6
caption: reversed and stitched: 1 → 6 and 4 → 7. before moves to node 4
---
values: D 3 2 1 6 5 4 7
pointers: before=6
dim: 0
highlight: 7
caption: walking ahead from 4 hits None after one node: 7 stays, return dummy.next
```

Checking that the group is complete *before* reversing it matters. Reversing first and
discovering a short group afterwards means reversing it back.

## The solution

```solution
```

**Why it works.** At the top of each loop iteration, everything from `dummy` to `before` is
finished: full groups reversed and linked in order. `before.next` is the first node not yet
processed. The look-ahead either finds `k` more nodes, which are then reversed and linked
between `before` and `after`, or finds fewer, in which case they are already correctly attached
after `before` and the answer is complete.

The steps in order:

**Step 1.** Walk `kth` exactly `k` steps from `before`; return `dummy.next` if it hits `None`.

**Step 2.** Save `after = kth.next` and `first = before.next` before anything is overwritten.

**Step 3.** Reverse from `first` to `kth` with `prev = after`, stopping when `cur` reaches
`after`.

**Step 4.** `before.next = kth`, then `before = first`.

Swapping the two lines of step 4 sets `first.next = kth`, which turns the group into a cycle.
Setting `before = kth` instead of `first` attaches the next group after the wrong node.

### The recursive version

Recursion reads well: reverse the first `k` nodes, and let the recursive call handle the rest.

```python
def reverseKGroup(self, head: ListNode | None, k: int) -> ListNode | None:
    node = head
    for _ in range(k):  # is there a full group?
        if node is None:
            return head  # no: leave the rest as it is
        node = node.next
    # node is the first node after the group. Reverse the group onto the reversed rest.
    prev, cur = self.reverseKGroup(node, k), head
    for _ in range(k):
        nxt = cur.next
        cur.next = prev
        prev, cur = cur, nxt
    return prev  # the group's old last node is its new first
```

It's O(n) time, but each group adds a stack frame: **O(n/k) space**, which misses the follow-up
([the call stack](#/algo/learn/complexity/the-call-stack)). With `k = 2` and
25,000 nodes that's 12,500 frames, more than Java and C++ allow in this app, so a recursive
solution in those languages fails the large tests.

## Complexity

- **Time: O(n).** Each node is visited once by the look-ahead and once by the reversal. The
  final short group is walked once by the look-ahead and left alone.
- **Space: O(1).** A dummy node and a handful of pointers; the nodes are reused.

## Pitfalls and variations

- **Counting the whole remaining list** before each group: O(n²/k) instead of O(n).
- **Reversing the short last group.** The problem says to leave it; check before reversing.
- **Forgetting `before.next = kth`.** The previous part still points at the group's old first
  node (now its tail), so the reversed group's other nodes drop out of the list.
- **Starting `prev` at `None`** without reconnecting `first.next = after` afterwards: the list
  ends after the first group.
- **Swap Nodes in Pairs** is this problem with `k = 2`.
- **Reverse the leftover too:** drop the completeness check, and reverse whatever is left.
- **Groups counted from the end** (the short group at the front): count the length once, skip
  `n % k` nodes, then run the same loop from there.
- **Reverse only one stretch** of the list, between two positions:
  [Reverse Linked List II](#/algo/problem/a153_reverse_linked_list_ii) uses the same
  before/after stitching once.

All of it is built from the [linked list techniques](#/algo/learn/patterns/linked-list-techniques)
primitives: a dummy head, in-place reversal, and a pointer walked a fixed number of steps.
