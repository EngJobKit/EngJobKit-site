**Hint 1.** Read the tokens from left to right. When you meet a number you can't use it yet: you
have to keep it until an operator arrives. When an operator arrives, which of the numbers you are
keeping does it work on?

**Hint 2.** An operator always uses the two values that were produced **most recently** and not
used yet. "Most recent first" is a
[stack](#/algo/learn/data-structures/stacks-and-queues).

**Hint 3.** Push each number. On an operator, pop twice: the first pop is the **right** operand,
the second the left one. Push the result back, since it is a value the next operator may need. At
the end, the stack holds one value: the answer.

**Hint 4.** Two details decide whether the answer is right. `"-6"` is a number, so compare tokens
with the four operator strings rather than looking at the first character. And Python's `//`
rounds down (`-17 // 5` is `-4`): divide the absolute values and fix the sign, or use
`int(a / b)`.
