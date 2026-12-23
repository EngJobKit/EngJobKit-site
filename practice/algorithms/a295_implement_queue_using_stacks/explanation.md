## Understand the problem

A [stack](#/algo/learn/data-structures/stacks-and-queues) is last in, first out: `pop` returns the
newest value. A queue is first in, first out: `pop` returns the oldest. With only stack operations,
the oldest value sits at the bottom, the one place a stack can't reach directly.

One fact unlocks the problem. Pop every value off one stack and push each onto another, and the
order **reverses**: the bottom value, the oldest, ends up on top.

| Call | Queue, front first | Returns |
|---|---|---|
| `push(1)`, `push(2)`, `push(3)` | 1 2 3 | |
| `pop()` | 2 3 | 1 |
| `push(4)` | 2 3 4 | |
| `pop()` | 3 4 | 2 |

Cases worth saying out loud:

- **Pushes between pops.** In Example 2, 3 and 4 arrive while 2 waits. They must not jump ahead
  of it.
- **`peek` changes nothing.** Two `peek` calls in a row return the same value.
- **`empty` after a mix of calls**: it must be true only when no value is anywhere.

## Brute force: pour there and back

Keep every value in one stack, newest on top. To reach the front, pour everything onto a spare
stack, take the top, and pour everything back:

```python
def pop(self) -> int:
    spare = []
    while self.stack:  # pour: the front ends up on top of spare
        spare.append(self.stack.pop())
    front = spare.pop()
    while spare:  # pour everything back
        self.stack.append(spare.pop())
    return front
```

It follows the rules, but every `pop` and `peek` moves all n values twice: O(n) per call, and
O(n²) for n pushes followed by n pops.

## The key insight: never pour back

Pouring back only restores an order that we are about to undo again. Instead, keep both stacks
for good:

- **`inbox`** takes every `push`. Its newest value is on top.
- **`outbox`** holds older values, already reversed: the oldest value of the whole queue is on its
  top, ready for `pop` and `peek`.

When `outbox` runs out, pour all of `inbox` into it. Only then: every value in `inbox` is newer
than every value in `outbox`, so pouring early would bury old values under new ones.

The table's calls, with each stack level as a row, the top row on top:

```grid
collabels: in out
rowlabels: 2 1 0
3 _
2 _
1 _
caption: push(1), push(2), push(3): all three go into inbox
---
collabels: in out
rowlabels: 2 1 0
_ 1
_ 2
_ 3
highlight: 0,1
caption: pop(): outbox is empty, so pour. The oldest, 1, lands on top
---
collabels: in out
rowlabels: 2 1 0
_ _
_ 2
4 3
highlight: 2,0
caption: pop() returned 1. push(4) goes into inbox, behind 2 and 3
```

```grid
collabels: in out
rowlabels: 2 1 0
_ _
_ _
4 3
caption: pop() returns 2 from outbox: no pouring needed
---
collabels: in out
rowlabels: 2 1 0
_ _
_ _
_ 4
highlight: 2,1
caption: pop() returned 3. The next pop() pours 4 across and returns it
```

## The solution

```solution
```

**Why it's correct.** The queue, front to back, is always `outbox` from top to bottom followed by
`inbox` from bottom to top. `push` adds to the end of that order, `pop` takes from its start, and
pouring, done only when `outbox` is empty, keeps it.

**What to watch for.** `peek` needs the same refill as `pop`, so both call one helper. `empty`
checks both stacks: values may be waiting in `inbox` while `outbox` is empty.

## Complexity

| Method | Time | Why |
|---|---|---|
| `push` | O(1) | one push onto `inbox` |
| `pop` | O(1) amortized | O(n) when it pours, O(1) otherwise |
| `peek` | O(1) amortized | the same as `pop` |
| `empty` | O(1) | two size checks |

The amortized bound comes from following a single value: it is pushed onto `inbox`, popped off
it, pushed onto `outbox` and popped off that. Four stack operations in its whole life, so n calls
cost O(n) in total, however the pours fall. This is one of the standard
[amortized analysis](#/algo/learn/complexity/amortized-analysis) examples. **Space: O(n)** for the
values in the queue.

## Pitfalls and variations

- **Pouring whenever `pop` is called**, not only when `outbox` is empty. In Example 2 it would
  put 3 and 4 on top of 2, and `pop` would return 4.
- **Using what the rules forbid.** `list.pop(0)` or a `deque` makes a working queue, but it
  answers a different question. The hidden tests reject the pour-there-and-back version written
  with stack operations, as Python loops. A list's `pop(0)` and `reverse()` run in C, fast enough
  at these sizes that no time limit catches them, so the rules have to.
- **Amortized is not worst case.** One unlucky `pop` still moves n values. If every call must be
  fast, say so: there are worst-case O(1) designs that move a few values on every call, but an
  interviewer rarely asks for them.

**Follow-up: a stack from queues.** The mirror problem allows only queue operations. After each
`push`, rotate the queue (pop from the front and push to the back, n - 1 times) so the newest
value comes to the front. `push` becomes O(n), and `pop` and `top` are O(1).

**Follow-up: a queue with `getMin`.** Make both stacks
[min stacks](#/algo/problem/a294_min_stack). Each knows its own minimum in O(1), and the queue's
minimum is the smaller of the two.
