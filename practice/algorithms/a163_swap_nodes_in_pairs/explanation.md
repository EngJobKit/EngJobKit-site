## Understand the problem

Walk the list two nodes at a time and swap each pair. A node left over at the end (odd length)
stays where it is.

| Input | Output |
|---|---|
| `[5, 6, 7, 8]` | `[6, 5, 8, 7]` |
| `[1, 2, 3]` | `[2, 1, 3]` |
| `[9]`, `[]` | unchanged |

The rule that makes this a linked list problem: swap the **nodes**, not the values. Swapping
`val` fields would pass the tests (they only see values), but it dodges the question, and in real
code a node often carries more than one field, or other code holds pointers to specific nodes.

Edge cases: the empty list, one node, and the head itself changing: after the first swap, the old
second node is the new head.

## Brute force

**Swap the values.** Walk in steps of two and exchange `a.val` and `a.next.val`. O(n) time, O(1)
space, and not allowed.

**Collect the nodes into an array**, swap neighbours in the array, then relink the nodes in their
new order. Correct, but **O(n) extra space** for something the list can do in place.

**Recursion** is short and correct: swap the first pair, and let the recursive call swap the rest.

```python
def swapPairs(self, head: ListNode | None) -> ListNode | None:
    if head is None or head.next is None:
        return head
    second = head.next
    head.next = self.swapPairs(second.next)  # the rest, already swapped
    second.next = head
    return second
```

It makes one call per pair, so it uses **O(n) stack space**: fine for the 1,000 nodes allowed here,
but an interviewer will ask for the iterative version, which needs only O(1). See
[the call stack](#/algo/learn/complexity/the-call-stack).

## The key insight: three links per pair, and a dummy in front

Swapping a pair changes exactly three links. Call the node before the pair `prev`, and the pair's
nodes `first` and `second`:

```mermaid
flowchart LR
  subgraph before [Before]
    direction LR
    P1[prev] --> F1[first] --> S1[second] --> R1[rest]
  end
  subgraph after [After]
    direction LR
    P2[prev] --> S2[second]:::accent --> F2[first]:::accent --> R2[rest]
  end
```

- `first.next = second.next`: `first` now skips to the rest of the list.
- `second.next = first`: `second` points back to `first`.
- `prev.next = second`: the link into the pair now enters at `second`.

**The order matters.** `second.next` holds the only pointer to the rest of the list. Copying it
into `first.next` before overwriting it means nothing is lost. Do `second.next = first` first and
the rest of the list is gone.

**The first pair has no `prev`.** A **dummy** node in front of the head gives it one, so the first
swap is like every other, and `dummy.next` is the new head at the end. This is the
[dummy head trick](#/algo/learn/patterns/dummy-heads-and-merging).

After a swap, `first` is the second node of the pair, so it is the `prev` of the next pair.
Example 1 (`D` is the dummy):

```linkedlist
values: D 5 6 7 8
pointers: prev=0 first=1 second=2
dim: 0
caption: start: prev on the dummy, the pair is (5, 6)
---
values: D 6 5 7 8
pointers: prev=2 first=3 second=4
dim: 0
highlight: 1 2
caption: three links changed; prev moves to 5, the pair is now (7, 8)
---
values: D 6 5 8 7
pointers: prev=4
dim: 0
highlight: 3 4
caption: fewer than two nodes after prev: stop, return dummy.next
```

## The solution

```solution
```

**Why it works.** At the top of each round, everything up to `prev` is swapped and linked
correctly, and `prev.next` is the first node not yet handled. If at least two nodes remain, the
three assignments put that pair in swapped order between `prev` and the rest, and `prev` moves to
the pair's new second node. If zero or one node remains, it is already in its final place, linked
from `prev`.

## Complexity

- **Time: O(n).** Each round handles two nodes with a constant number of pointer changes.
- **Space: O(1).** A dummy node and three pointers. The recursive version is O(n) for its stack.

## Pitfalls and variations

- **Returning `head`.** After the first swap the old head is the second node, so `return head`
  drops the first node of the result. Return `dummy.next`.
- **Moving `prev` to `second`.** After the swap `second` is in front, so `prev = second` makes the
  next round swap `first` with the node after it, overlapping pairs. `prev` must move to `first`.
- **The loop condition.** `while prev.next and prev.next.next` checks that a whole pair exists.
  Checking only `prev.next` crashes on an odd length, where `second` is `None`.
- **Follow-up: reverse every k nodes** (Reverse Nodes in k-Group). This problem is k = 2. For
  general k, check that k nodes remain, reverse those k with the usual three-pointer loop
  ([reversing in place](#/algo/learn/patterns/reversing-in-place)), and link the reversed block
  between `prev` and the rest, exactly as here.
- **Swap the k-th node from the start with the k-th from the end**: find both with a fixed gap, as
  in [Remove Nth Node From End of List](#/algo/problem/a41_remove_nth_node_from_end_of_list).
- **Odd and even regrouping** is another way of rewiring by position:
  [Odd Even Linked List](#/algo/problem/a159_odd_even_linked_list).
