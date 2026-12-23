Design a stack of integers that can also tell you, at any moment, the smallest value it holds.
Write the class `MinStack`:

- `MinStack()` creates an empty stack.
- `push(val)` puts `val` on top of the stack.
- `pop()` removes the value on top. It returns nothing.
- `top()` returns the value on top, without removing it.
- `getMin()` returns the smallest value in the stack, without removing anything.

**Every method must take O(1) time.** Scanning the stack inside `getMin` gives the right answer,
but it is O(n) per call, and the point of the problem is to avoid it.

**Example 1**

```
MinStack()
push(4)
push(7)
push(1)
getMin()   → 1
pop()
getMin()   → 4
top()      → 7
```

While 1 is on the stack it is the smallest. Once `pop()` removes it, the smallest is 4 again, even
though 4 is not on top: the 7 is.

```array
label: stack
direction: vertical
values: 4 7 1
pointers: top=2
caption: before pop(): getMin() is 1
---
label: stack
direction: vertical
values: 4 7
pointers: top=1
caption: after pop(): top() is 7 and getMin() is 4
```

**Example 2**

```
MinStack()
push(6)
push(3)
push(3)
pop()
getMin()   → 3
pop()
getMin()   → 6
```

The minimum 3 was pushed twice. Popping one copy leaves the other, so the minimum is still 3. Only
when both are gone does it go back to 6.

**Example 3**

```
MinStack()
push(-5)
pop()
push(9)
getMin()   → 9
top()      → 9
```

The stack was emptied, so -5 no longer counts.

**Constraints**

- `-2^31 <= val <= 2^31 - 1`
- `pop`, `top` and `getMin` are only called when the stack is not empty.
- At most 30,000 calls in total.
