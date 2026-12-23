Build a first-in, first-out queue of integers out of stacks. Write the class `MyQueue`:

- `MyQueue()` creates an empty queue.
- `push(x)` adds `x` at the back of the queue.
- `pop()` removes the value at the front of the queue and returns it.
- `peek()` returns the value at the front, without removing it.
- `empty()` returns `True` if the queue holds no values, and `False` otherwise.

The catch is what you may build it from: only stacks, used only through stack operations. That
means push onto the top, look at the top, pop the top, read the size and check whether it is
empty. In Python, use lists with `append`, `pop()`, `[-1]` and `len` only: no `pop(0)`, `insert`,
slicing, `reverse` or `deque`.

**Each method must take O(1) amortized time:** any sequence of n calls takes O(n) time in total,
even if a single call now and then takes longer.

**Example 1**

```
MyQueue()
push(8)
push(3)
peek()    → 8
push(5)
pop()     → 8
pop()     → 3
empty()   → False
pop()     → 5
empty()   → True
```

Values leave in the order they arrived: 8, then 3, then 5. `peek` shows the 8 without removing
it.

**Example 2**

```
MyQueue()
push(1)
push(2)
pop()     → 1
push(3)
push(4)
pop()     → 2
pop()     → 3
peek()    → 4
```

3 and 4 arrive while 2 is still waiting, so 2 must leave before either of them.

**Constraints**

- `-10^9 <= x <= 10^9`
- `pop` and `peek` are only called when the queue is not empty.
- At most 30,000 calls in total.
