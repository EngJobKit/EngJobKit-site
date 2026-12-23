**Hint 1.** Simulate the typing: push each letter onto a stack, and pop on `#` if the stack isn't
empty. Then compare the two results. That's O(n) time and O(n) space. What would you need to skip
the stacks?

**Hint 2.** Reading from the left, you can't tell whether a letter survives until you've seen what
comes after it. Reading from the **right**, you can: a `#` you have just passed will delete the
next letter you reach.

**Hint 3.** Walk each string from its end with a counter of pending backspaces. A `#` adds one; a
letter with pending backspaces uses one up and is skipped; a letter with none is the next character
of the final text.

**Hint 4.** Move two pointers, one per string, to their next surviving letters, and compare them.
If they differ, return `False`. If one string runs out of surviving letters, the answer is whether
the other has run out too.
