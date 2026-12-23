**Hint 1.** A single variable holding the minimum handles `push` easily: compare and keep the
smaller. The trouble is `pop`. If it removes the minimum, what is the minimum of what's left, and
how could you know without scanning?

**Hint 2.** A stack only changes at the top. While a value sits in the stack, nothing below it can
be pushed or popped. So "the smallest value at or below this one" never changes for as long as
this value is there.

**Hint 3.** Store that number with each value when you push it: keep pairs `(value, minimum so
far)`. It is a [running minimum](#/algo/learn/patterns/running-state-in-one-pass), saved at every
step so that `pop` can step back to it.

**Hint 4.** `push(val)` stores `min(val, minimum on the current top)`, or `val` when the stack is
empty. `pop` just removes the top pair, and `getMin` reads the minimum from the new top. Every
call is O(1).
