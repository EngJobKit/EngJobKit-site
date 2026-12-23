## Understand the problem

Call one step `f(x)`: the sum of the squares of the digits of `x`. Example 1 is the chain
23 → 13 → 10 → 1. A chain could do three things: reach 1, go round a loop, or grow forever. The
third can't happen, because `f` shrinks big numbers fast. A number with d digits is at most d nines,
so `f` of it is at most 81 · d:

| Digits | Largest number | Largest `f` |
|---|---|---|
| 1 | 9 | 81 |
| 3 | 999 | 243 |
| 4 | 9,999 | 324 |
| 10 | 9,999,999,999 | 810 |

So one step takes any input below 1,000, and from then on every number is at most 243. With only
243 values left, the chain must reach 1 or repeat a number, and once it repeats it loops forever.
In fact every unhappy number ends in the same loop of eight: 4, 16, 37, 58, 89, 145, 42, 20.

Cases worth saying out loud: `n = 1` is happy before any step, a power of ten is happy after one
step, and a number on the loop (4, 145) is unhappy right away.

## Brute force: remember every number

Follow the chain and keep a [set](#/algo/learn/data-structures/hash-maps-and-sets) of the numbers
seen. Reaching 1 means happy, and meeting a number again means a loop without 1:

```python
def is_happy(n: int) -> bool:
    seen = set()
    while n != 1 and n not in seen:
        seen.add(n)
        n = sum(int(d) ** 2 for d in str(n))
    return n == 1
```

This is correct, and fast: the chain is a few dozen numbers long at most. It uses memory for the
set, though, and the usual follow-up is: can you do it in O(1) space?

## The key insight: it's a linked list with a cycle

Every number has exactly one next number, `f(x)`, so the chain is a linked list whose `next` is
computed rather than stored. It always ends in a cycle: either the loop of eight, or 1 pointing to
itself (1² = 1). The question is only **which cycle** the list ends in.

Detecting a cycle without a set is what
[fast and slow pointers](#/algo/learn/patterns/fast-and-slow-pointers) do (Floyd's algorithm). The
slow pointer moves one step per round and the fast one two. Once both are on the cycle, the fast
one closes the gap by one step each round, so it lands exactly on the slow one within one lap. If
the cycle is just 1, the fast pointer gets there first, and we can stop at once.

The chain from 11 (Example 2). After 20 it goes back to 4, at index 2:

```array
label: chain
values: 11 2 4 16 37 58 89 145 42 20
pointers: slow=0 fast=1
caption: start: slow at 11, fast one step ahead at 2
---
label: chain
values: 11 2 4 16 37 58 89 145 42 20
pointers: slow=2 fast=5
caption: after 2 rounds: slow at 4, fast at 58
---
label: chain
values: 11 2 4 16 37 58 89 145 42 20
pointers: slow=4 fast=9
caption: after 4 rounds: fast is at 20, the end of the loop
---
label: chain
values: 11 2 4 16 37 58 89 145 42 20
pointers: slow=5 fast=3
caption: round 5: fast goes 20, 4, 16, round the loop again
---
label: chain
values: 11 2 4 16 37 58 89 145 42 20
pointers: slow=7 fast=7
highlight: 7
caption: round 7: both at 145, a loop without 1. Not happy
```

From 23, the fast pointer reaches 1 after one round, and the answer is `True`:

```array
label: chain
values: 23 13 10 1
pointers: slow=1 fast=3
highlight: 3
caption: round 1: fast moved 13, 10, 1. Happy
```

## The solution

```solution
```

Two details make the loop right:

- **Start `fast` one step ahead.** With both at `n`, the condition `slow != fast` would be false
  before the first round.
- **Stop as soon as `fast` is 1.** A loop that contains 1 is just 1 itself, so meeting anywhere
  else means a loop without 1, and `fast == 1` is the answer in both cases.

`next_number` peels digits off with `divmod(x, 10)` instead of converting to a string: the same
result, without building a string at every step.

## Complexity

- **Time: O(log n).** The first step reads the 10 or fewer digits of `n`. After that every number
  is at most 810, then at most 243, so each step reads three digits at most, and the pointers meet
  or reach 1 within a bounded number of rounds (the tail plus about one lap of the loop).
- **Space: O(1)**: two numbers, instead of the set.

No time limit can tell the two versions apart, since both finish in microseconds, so the tests
accept either. An interviewer who asks for O(1) space wants the two pointers.

## Pitfalls and variations

- **`while n != 1` with no cycle check** never ends on an unhappy number.
- **Hard-coding the loop**, `while n not in (1, 4)`, works because every unhappy chain passes
  through 4, but only if you can justify that fact. The general method needs no such knowledge.
- **Both pointers starting at `n`** with a `while slow != fast` loop: the loop body never runs.
- **Follow-up: where does the cycle start?** (Linked List Cycle II.) After the pointers meet,
  move one back to the start and step both one at a time; they meet at the cycle's first node. For
  11 that is 4.
- **The same trick elsewhere.** Any "apply a function over and over" sequence on a finite set of
  values ends in a cycle: Find the Duplicate Number treats an array as `i → nums[i]` and finds the
  cycle the same way.
