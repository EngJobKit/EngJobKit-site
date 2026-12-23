## Understand the problem

A palindrome reads the same in both directions, so each value must equal its mirror: the first
equals the last, the second equals the second-to-last, and so on inwards.

```linkedlist
values: 2 5 0 5 2
highlight: 0 1 3 4
caption: 2 = 2 and 5 = 5: a palindrome. The middle 0 has no partner
---
values: 1 4 2 1
highlight: 1 2
caption: 1 = 1, but 4 ≠ 2: not a palindrome
```

Cases worth naming before coding:

- **Odd length**: the middle node pairs with itself and never decides the answer.
- **One node**: always a palindrome. **Two nodes**: a palindrome only if they are equal.
- **Compare values, not nodes**: two different nodes holding the same value count as equal.

On an array this is two indices moving inwards. The difficulty is that a singly linked list only
walks forwards, and the follow-up forbids copying it.

## Brute force

**Copy the values into a Python list** and check `values == values[::-1]`. O(n) time, **O(n)
space**. It's the right first answer to give, and the tests accept it (they can't measure memory).
The follow-up asks for O(1) space.

**Walk to each mirror.** Keep the list as it is and, for the node at index `i`, walk from the head
to index `n - 1 - i`. O(1) space, but about `3n² / 8` steps: **O(n²)**, some 150 million for 20,000
nodes. The hidden tests of that size reject it.

**Recursion** can compare the list against itself on the way back up the call stack, but it makes
one call per node: **O(n) stack space**, which is no better than the array, and on 20,000 nodes it
overflows the stack in Java and C++ here.

## The key insight: reverse the second half

A palindrome's second half, read backwards, equals its first half. We can't read backwards, but
we can **reverse the second half in place** and then read it forwards. Three standard
[linked list techniques](#/algo/learn/patterns/linked-list-techniques) in a row, the same ones as
in [Reorder List](#/algo/problem/a40_reorder_list):

```mermaid
flowchart LR
  A["Step 1: find the end<br/>of the first half"] --> B["Step 2: reverse<br/>the second half"] --> C["Step 3: compare<br/>the halves"] --> D["Step 4: reverse it back"]
```

**Step 1.** Slow and fast pointers stop `slow` on the last node of the first half. With an odd
length that is the middle node, so the second half is never the longer one.

```linkedlist
values: 2 5 0 5 2
pointers: slow=0 fast=0
---
values: 2 5 0 5 2
pointers: slow=1 fast=2
---
values: 2 5 0 5 2
pointers: slow=2 fast=4
highlight: 0 1 2
caption: fast can't move two more: slow (0) ends the first half
```

**Step 2.** Reverse everything after `slow`, with the three-pointer loop from
[reversing in place](#/algo/learn/patterns/reversing-in-place).

**Step 3.** Walk both halves together, comparing values, until the reversed half runs out.

```linkedlist
label: first
values: 2 5 0
pointers: a=0
dim: 2
---
label: reversed
values: 2 5
pointers: b=0
caption: 2 = 2, then 5 = 5, then the reversed half ends: a palindrome
```

The middle 0 (dimmed) is still in the first half but never compared, because the walk stops when
the shorter, reversed half ends.

**Step 4.** Reverse the second half again and reattach it: `first_end.next = reverse(second)`.
The method only answers a question, so it shouldn't leave the caller's list scrambled.

## The solution

```solution
```

**Why it works.** After step 2 the k-th node of the reversed half (from 0) is the node at index
`n - 1 - k` of the original list, and the k-th node from the head is at index `k`. Walking both
in step compares every value in the first half with its mirror. The reversed half has `⌊n / 2⌋`
nodes, so every pair is checked and an odd middle is skipped.

**Watch for** the early exit: on a mismatch, `break` rather than `return`, so the restore in step
4 still runs.

## Complexity

- **Time: O(n).** Finding the middle walks the list once; each reversal and the comparison touch
  about `n / 2` nodes.
- **Space: O(1).** A few pointers; the reversal reuses the nodes. Compare that with the O(n) of
  the array or the recursion: see [space complexity](#/algo/learn/complexity/space-complexity).

## Pitfalls and variations

- **Returning without restoring.** The answer is still right, but the caller's list now ends
  halfway. An interviewer often asks: "what if another thread reads the list while you work?" The
  honest answer is that this approach briefly breaks the list, so it needs a lock or the O(n)
  copy.
- **Comparing until the first half ends.** With an odd length the first half is one longer, and
  `b` is `None` on the last step. Loop on the second half.
- **Off-by-one on the middle.** `while fast.next and fast.next.next` keeps the middle node in the
  first half. With `while fast and fast.next`, `slow` stops on the start of the second half
  instead; reverse from `slow` itself then, and be careful about where the halves meet.
- **The same three steps** find the [maximum twin sum](#/algo/problem/a160_maximum_twin_sum_of_a_linked_list)
  (add instead of compare) and reorder a list ([Reorder List](#/algo/problem/a40_reorder_list)).
- **Palindromes elsewhere**: on a string, two indices from both ends. The longest palindromic
  substring is a different problem; see
  [Longest Palindromic Substring](#/algo/problem/a26_longest_palindromic_substring).
