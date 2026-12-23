## Understand the problem

Fold the list in half: the first node lands on the last, the second on the second-to-last, and the
two middle nodes on each other. Each pair is a pair of twins; return the largest pair sum.

```linkedlist
values: 7 1 1 4 2 5
pointers: i=0 twin=5
highlight: 0 5
caption: Example 2: index i pairs with index n - 1 - i. (7, 5) = 12 is the largest
```

Points to settle:

- The length is always **even**, so every node has exactly one twin and there is no unpaired
  middle node.
- The answer is the largest **sum**, not the pair holding the largest value: in
  `[100, 1, 60, 60, 1, 1]` the 100 is paired with a 1, and the answer is 60 + 60 = 120.
- Values are positive and at most 10^5, so a sum is at most 2 × 10^5: no overflow in Java or C++.

## Brute force

**Copy the values into an array**, then take `max(a[i] + a[n - 1 - i])` over the first half. O(n)
time, **O(n) extra space**. This is a fine first answer and the tests accept it (they can't
measure memory). The interviewer's follow-up is to do it in O(1) extra space.

**Walk to each twin.** Without the array, the first-half node at index `i` needs the node at
`n - 1 - i`, and a singly linked list reaches it only by walking from the head. That is about
`3n² / 8` steps in all, **O(n²)**: some 150 million for 20,000 nodes. The hidden tests of that size
reject it.

## The key insight: reverse the second half

The twins of the first half, in order, are the second half read **backwards**. Reverse the second
half in place and it reads in exactly that order, so two pointers walking forwards meet twin after
twin. This is the same trick as [Reorder List](#/algo/problem/a40_reorder_list) and
[Palindrome Linked List](#/algo/problem/a162_palindrome_linked_list).

**Step 1: find the second half.** Move `slow` one node and `fast` two nodes per step. With an even
length, `fast` falls off the end exactly when `slow` reaches index `n / 2`, the first node of the
second half. See [fast and slow pointers](#/algo/learn/patterns/fast-and-slow-pointers).

```linkedlist
values: 7 1 1 4 2 5
pointers: slow=0 fast=0
---
values: 7 1 1 4 2 5
pointers: slow=1 fast=2
---
values: 7 1 1 4 2 5
pointers: slow=2 fast=4
---
values: 7 1 1 4 2 5
pointers: slow=3 fast=6
highlight: 3 4 5
caption: fast is past the end: slow is on index 3, the start of the second half
```

**Step 2: reverse it** with the usual three-pointer loop
([reversing in place](#/algo/learn/patterns/reversing-in-place)). The first half's last node,
1 at index 2, still points at 4, which is now the **tail** of the reversed half.

```linkedlist
label: first
values: 7 1 1 4
highlight: 3
---
label: second
values: 5 2 4
highlight: 2
caption: 5 → 2 → 4 → None: 4 is now the last node of both walks
```

**Step 3: walk both in step** and keep the largest sum. Stop when the reversed half runs out: it
has exactly `n / 2` nodes.

```linkedlist
label: first
values: 7 1 1
pointers: a=0
---
label: second
values: 5 2 4
pointers: b=0
caption: 7 + 5 = 12, then 1 + 2 = 3, then 1 + 4 = 5. The largest is 12
```

## The solution

```solution
```

**Why it works.** After the reversal, the k-th node of the reversed half (from 0) is the node that
was at index `n - 1 - k`, and the k-th node from the head is at index `k`. Walking both in step
pairs every index `k < n / 2` with its twin, once each, so the maximum over the walk is the
maximum twin sum.

**Restoring the list.** The method reads the list, so it shouldn't leave it changed. Reversing the
second half again puts it back, and since the first half's last node kept pointing at node
`n / 2` throughout, the list is whole again. The tests don't check this, but an interviewer will
notice whether you mention it.

## Complexity

- **Time: O(n).** Finding the middle walks the list once; each reversal and the paired walk touch
  `n / 2` nodes.
- **Space: O(1).** A few pointers. Reversing in place reuses the nodes.

A **stack** is the other common answer: push the first half's values while finding the middle,
then pop one per node of the second half. It reads naturally, but it is O(n) space, the same as
the array.

## Pitfalls and variations

- **Using the other middle loop.** With `while fast.next and fast.next.next`, `slow` stops one
  node earlier, on the first half's last node, and the second half starts at `slow.next`. Both
  loops work if you use them consistently. Mixing them is off by one: the walk either pairs a
  node with itself or skips the middle pair.
- **Summing the largest values instead of twins.** The "largest value has a small twin" test
  catches it.
- **Forgetting to restore the list** is harmless here but a bug in code where the caller keeps
  using the list. Say it out loud even if you skip it.
- **Follow-up: odd lengths.** Decide what the middle node pairs with (itself, or nothing). Finding
  the middle with `while fast and fast.next` then puts the middle node at the start of the second
  half; skip it with `slow.next` before reversing.
- **The same three steps** check for a palindrome (compare instead of add):
  [Palindrome Linked List](#/algo/problem/a162_palindrome_linked_list), and weave the halves
  together: [Reorder List](#/algo/problem/a40_reorder_list).
