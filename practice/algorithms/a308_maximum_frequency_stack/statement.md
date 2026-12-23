Design a stack whose `pop` removes the most frequent value instead of the top one. Implement the
class `FreqStack`:

- `FreqStack()` creates an empty stack.
- `push(val)` puts the integer `val` on top of the stack.
- `pop()` removes and returns the **most frequent** value: the one with the most copies in the
  stack right now. If several values are equally frequent, it takes the one with a copy closest
  to the top of the stack, and removes that copy.

A value's frequency counts only the copies still in the stack, so every pop of it lowers its
frequency by one. `pop()` is only called when the stack isn't empty. Aim for O(1) per call.

Each test makes a sequence of calls on one new `FreqStack` and checks what every call returns. In
the examples, `->` shows a call's result; `push` returns nothing.

**Example 1**

```
FreqStack()
push(4)
push(9)
push(4)
push(6)
push(9)
push(4)
pop()   -> 4
pop()   -> 9
pop()   -> 4
pop()   -> 6
```

```array
label: stack
direction: vertical
values: 4 9 4 6 9 4
highlight: 5
caption: 4 has three copies, the most, so the first pop takes its top copy
```

After that, 4 and 9 have two copies each. The top copy of 9 is nearer the top than any 4, so 9
goes next. Then 4 is the only value with two copies. Finally 4, 9 and 6 have one copy each, and
6 is on top.

**Example 2**

```
FreqStack()
push(5)
push(5)
pop()   -> 5
push(7)
pop()   -> 7
pop()   -> 5
```

The first pop leaves one 5. Then 5 and 7 have one copy each, and 7 is nearer the top.

**Constraints**

- `0 <= val <= 10^9`
- `pop()` is only called when the stack isn't empty.
- At most `2 * 10^4` calls in total.
