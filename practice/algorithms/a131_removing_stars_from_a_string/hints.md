**Hint 1.** Deleting characters from the middle of a string is slow: strings can't be changed in
place, so every deletion copies the rest. Can you build the answer as you read `s` instead of
editing `s`?

**Hint 2.** Read `s` from left to right and keep the letters that are still there. When a star
arrives, which of those letters does it remove?

**Hint 3.** Always the one added most recently: last in, first out. Keep the surviving letters on a
[stack](#/algo/learn/data-structures/stacks-and-queues): push each letter, pop on each star.

**Hint 4.** In Python a list is the stack (`append`, `pop`), and `"".join(stack)` turns it into the
answer at the end, in O(n). Don't build a string with `result = result[:-1]` on every star: each
slice copies the whole string.
