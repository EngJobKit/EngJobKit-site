## Understand the problem

Three of the four methods are an ordinary
[stack](#/algo/learn/data-structures/stacks-and-queues): with a Python list, `push` is `append`,
`pop` is `pop()` and `top` is `stack[-1]`, all O(1). The whole problem is `getMin`, which must also
be O(1) while values come and go.

Follow one sequence of calls. The stack is written bottom to top:

| Call | Stack afterwards | Minimum afterwards |
|---|---|---|
| `push(5)` | 5 | 5 |
| `push(8)` | 5 8 | 5 |
| `push(2)` | 5 8 2 | 2 |
| `push(6)` | 5 8 2 6 | 2 |
| `pop()` | 5 8 2 | 2 |
| `pop()` | 5 8 | **5** |

The last row is the hard one. The 2 has gone and the minimum goes back to 5, a value buried under
the 8. Whatever we store must still know about that 5.

Cases worth saying out loud:

- **The minimum pushed twice.** Popping one copy must leave the minimum unchanged (Example 2).
- **The minimum deep in the stack**, under larger values pushed later.
- **Emptied and refilled.** An old minimum must not outlive its value (Example 3).
- **The full 32-bit range.** Tricks that store differences between values overflow a 32-bit
  `int` (see the variations).

## Brute force: scan on every getMin

Keep a plain list and scan it when asked:

```python
def getMin(self) -> int:
    return min(self.stack)
```

It is obviously right, but O(n) per call. With 15,000 values on the stack, 15,000 `getMin` calls
compare over 200 million values.

**A better try: remember the minimum.** Keep one variable `low` and update it in `push` with
`low = min(low, val)`. Now `push` and `getMin` are O(1). But when `pop` removes the value equal
to `low`, the variable knows nothing about the minimum of what's left, so the only option is to
scan again. Push falling values and then pop them, and every pop is an O(n) scan. One number can
hold the current minimum, but not the one before it, or the one before that.

The hidden tests' time limit catches the scan in every `getMin`. The remember-the-minimum version
only slows down when the minimum is popped, and tests of a practical size can't punish that
reliably in Python, but an interviewer will point at its O(n) `pop` straight away.

## The key insight: a stack never changes below its top

While a value sits in the stack, nothing beneath it can change: only the top is pushed or popped.
So "the smallest value at or below this one" is fixed from the moment the value is pushed until
the moment it is popped.

That means each value can carry it. Store pairs `(value, minimum at or below it)`. When a value is
pushed, its minimum is the smaller of the value itself and the minimum the old top carries. The
pair on top then always holds the minimum of the whole stack. It is a
[running minimum](#/algo/learn/patterns/running-state-in-one-pass), saved at every step so that a
pop can step back to the one before.

The same calls, with each stack level shown as a row, the top row on top:

```grid
collabels: val min
rowlabels: 3 2 1 0
_ _
_ _
_ _
5 5
highlight: 3,1
caption: push(5): nothing below, so its minimum is 5
---
collabels: val min
rowlabels: 3 2 1 0
_ _
_ _
8 5
5 5
highlight: 2,1
caption: push(8): min(8, 5) = 5
---
collabels: val min
rowlabels: 3 2 1 0
_ _
2 2
8 5
5 5
highlight: 1,1
caption: push(2): min(2, 5) = 2
---
collabels: val min
rowlabels: 3 2 1 0
6 2
2 2
8 5
5 5
highlight: 0,1
caption: push(6): min(6, 2) = 2. getMin() reads the top row: 2
```

Popping just removes the top row. The row underneath was written before the popped value
existed, so its minimum is still right:

```grid
collabels: val min
rowlabels: 3 2 1 0
_ _
2 2
8 5
5 5
highlight: 1,1
caption: pop() removes 6: the minimum is still 2
---
collabels: val min
rowlabels: 3 2 1 0
_ _
_ _
8 5
5 5
highlight: 2,1
caption: pop() removes 2: the 8 row remembers that the minimum below it is 5
```

The 5 buried at the bottom was never lost. It had been copied into the 8's row when 8 was pushed.

## The solution

```solution
```

**Why it works.** By induction on the calls: an entry's stored minimum is right when it is pushed
(the minimum of its value and of everything below, which the old top already summarized), and it
stays right while the entry is in the stack, because nothing below it changes until it is popped.
So the top entry's minimum is always the minimum of the whole stack.

**What to watch for.** Check for an empty stack in `push` before reading the old top. And keep
`top` and `getMin` reading different halves of the pair: in Example 1, `top()` is 7 while
`getMin()` is 4.

## Complexity

| Method | Time | Why |
|---|---|---|
| `push` | O(1) | one comparison and an append |
| `pop` | O(1) | removes the top pair, nothing to recompute |
| `top` | O(1) | reads the top pair |
| `getMin` | O(1) | reads the top pair |

**Space: O(n)** for n values on the stack: two numbers per value. A list's `append` is O(1)
[amortized](#/algo/learn/complexity/amortized-analysis), which is what an interviewer means by O(1)
here.

## Pitfalls and variations

**Two stacks instead of pairs.** A common version keeps the values on one stack and the minimums
on a second, pushing to the second only when the new value is a new minimum or ties it:

```python
def push(self, val: int) -> None:
    self.stack.append(val)
    if not self.mins or val <= self.mins[-1]:
        self.mins.append(val)


def pop(self) -> None:
    if self.stack.pop() == self.mins[-1]:
        self.mins.pop()
```

It saves space when the minimum rarely changes. The `<=` matters: with `<`, pushing 3 twice records
only one 3 on the second stack, and the first `pop` of a 3 loses the minimum while the other 3 is
still there (Example 2).

**Comparing boxed integers in Java.** With two `Deque<Integer>` stacks,
`stack.peek() == mins.peek()` compares object references, which only happens to work for values
from -128 to 127. Use `.equals`, or unbox into `int` first.

**One number per value.** A trick stores `val - min` instead of `val`, and recovers both from the
sign of the stored difference. It saves the second number, but the difference of two 32-bit
values needs 33 bits, so Java needs `long` and C++ `long long`. Mention it if asked to save space,
but the pairs are easier to get right.

**Follow-up: a max stack with `popMax`.** Reading the maximum works the same way. Removing it from
the middle of the stack does not: that needs a sorted structure or a heap with lazy deletion, and
O(log n) per call.

**Follow-up: a min queue.** A queue built from two stacks, as in
[Implement Queue using Stacks](#/algo/problem/a295_implement_queue_using_stacks), gets an O(1)
minimum if both of its stacks are min stacks: the queue's minimum is the smaller of the two. The
same goal for a sliding window is usually met with a
[monotonic deque](#/algo/learn/patterns/stacks-and-monotonic-stacks).
