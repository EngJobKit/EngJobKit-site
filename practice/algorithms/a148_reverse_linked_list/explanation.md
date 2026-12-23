## Understand the problem

Every arrow flips direction, so the old tail becomes the head:

| Input | Output |
|---|---|
| `[3, 8, 1, 6]` | `[6, 1, 8, 3]` |
| `[4, 9]` | `[9, 4]` |
| `[7]` | `[7]` |
| `[]` | `[]` |

The nodes themselves don't move or change value. Only their `next` pointers change: the node
holding 3 ends with `next = None`, and the node holding 6, which had `next = None`, now points
at 1. The method returns the new head because the caller's `head` still refers to the node
holding 3, which is now the tail.

Edge cases: the empty list (return `None`) and a single node (return it unchanged). Repeated
values don't matter, since we move nodes, never compare values.

## Brute force

Two easy approaches, each with a cost:

- **Copy the values out.** Walk the list into a Python list, then walk it again writing the
  values back in reverse order. O(n) time, but **O(n) extra space**, and it changes values
  instead of links, which an interviewer will point out (a node may carry more than a number).
- **Repeatedly move the tail.** Walk to the second-to-last node, detach the last node and append
  it to a new list, then repeat on what is left. O(1) space, but each walk is O(n), so
  **O(n²) time**: about 450 million steps for 30,000 nodes. The large hidden tests reject it.

## The key insight: flip one arrow per step

Walk the list once, and at each node point its arrow backwards. The catch is that a singly
linked list only knows its way forwards: once `cur.next` is overwritten, the rest of the list is
unreachable unless we saved it first. So each step uses three names, as in
[reversing in place](#/algo/learn/patterns/reversing-in-place):

- `prev`: the head of the part already reversed (`None` at first),
- `cur`: the node being flipped,
- `nxt`: the node after `cur`, saved before the flip.

Here is the middle of Example 1, after two steps: 3 and 8 already point backwards, 1 and 6 not
yet.

```mermaid
flowchart LR
  N1([None]):::muted
  A(("#nbsp;3#nbsp;")) --> N1
  B(("#nbsp;8#nbsp;")) --> A
  C(("#nbsp;1#nbsp;")) --> D(("#nbsp;6#nbsp;")) --> N2([None]):::muted
  P[prev]:::warn -.-> B
  K[cur]:::warn -.-> C
```

The next step saves `nxt = 6`, points 1 at 8 (`cur.next = prev`), then moves `prev` to 1 and
`cur` to 6. Another way to see it: there are always two lists, and each step moves the front
node of the second list onto the front of the first.

```linkedlist
label: prev
values: 3
---
label: cur
values: 8 1 6
caption: step 1: 3 moved over, and its next is now None
---
label: prev
values: 8 3
---
label: cur
values: 1 6
caption: step 2: 8 moved to the front of the reversed part
---
label: prev
values: 1 8 3
---
label: cur
values: 6
caption: step 3
---
label: prev
values: 6 1 8 3
caption: step 4: cur is None, so prev is the whole reversed list
```

## The solution

```solution
```

**Why it works.** At the top of every loop, `prev` is the reversed version of the nodes already
visited and `cur` is the untouched rest, and together they hold every node exactly once. Each
step moves one node from the rest to the front of the reversed part, so after n steps the rest
is empty and `prev` is the whole list, reversed. The empty list skips the loop and returns
`None`; a single node gets `next = None` (it already had it) and is returned.

The order of the four lines matters. Save `nxt` first, then flip, then advance `prev` before
`cur`. Swapping the last two would set `prev` to the node after `cur`.

### The recursive version

Reverse everything after `head`, which returns the new head (the old tail). The node after
`head` is now the *tail* of that reversed part, so hang `head` after it:

```python
def reverseList(self, head: ListNode | None) -> ListNode | None:
    if head is None or head.next is None:
        return head  # zero or one node: already reversed
    new_head = self.reverseList(head.next)  # reverses 8 -> 1 -> 6 into 6 -> 1 -> 8
    head.next.next = head  # 8 was after 3, and is now the tail: point it back at 3
    head.next = None  # 3 is the new tail
    return new_head
```

It's short and interviewers like to see it, but it makes one call per node, so the call stack
grows to n frames: **O(n) space**, which is why the loop is the better answer
([recursion uses space](#/algo/learn/complexity/space-complexity)). Standard Python stops at
1,000 frames by default. In this app Python allows far more, but Java and C++ stop after a few
thousand calls, so a recursive solution in those languages fails the 25,000-node tests.

## Complexity

- **Time: O(n).** One pass, a constant amount of work per node.
- **Space: O(1)** for the loop: three pointers, and the nodes are reused. The recursive
  version uses O(n) for the call stack.

## Pitfalls and variations

- **Not saving `nxt`.** After `cur.next = prev`, `cur.next` no longer leads to the rest of the
  list, and the loop ends after one node.
- **Returning `head`.** After the loop, `head` is the tail: the result is a one-node list.
- **Forgetting `head.next = None` in the recursion.** The old head keeps pointing at the second
  node, which now points back at it: a two-node cycle at the end of the list.
- **Reverse only part of the list:** [Reverse Linked List II](#/algo/problem/a153_reverse_linked_list_ii)
  reverses positions `left` to `right`, and
  [Reverse Nodes in k-Group](#/algo/problem/a152_reverse_nodes_in_k_group) reverses every block
  of k nodes. Both reuse this loop and add the bookkeeping for reconnecting the ends.
- **Reverse half the list:** [Reorder List](#/algo/problem/a40_reorder_list) and Palindrome
  Linked List reverse the second half in place.
- **Digits stored most significant first:** to add two such numbers, one way is to reverse both
  lists and then add them as in [Add Two Numbers](#/algo/problem/a150_add_two_numbers).
- **A doubly linked list:** swap each node's `prev` and `next`; the old tail is the new head.
