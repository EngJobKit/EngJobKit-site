Given an integer `n`, return every string made of exactly `n` opening parentheses `(` and `n`
closing parentheses `)` that is **balanced**:

- reading from left to right, every `)` closes an earlier `(` that is still open, and
- nothing is left open at the end.

Each balanced string must appear exactly once. Return them in any order.

**Example 1**

```
Input:  n = 2
Output: ["(())", "()()"]
```

With two pairs, the second pair goes either inside the first or after it. Strings like `"())("`
have the right counts but aren't balanced: the second `)` has nothing left to close.

**Example 2**

```
Input:  n = 4
Output: ["(((())))", "((()()))", "((())())", "((()))()", "(()(()))",
         "(()()())", "(()())()", "(())(())", "(())()()", "()((()))",
         "()(()())", "()(())()", "()()(())", "()()()()"]
```

There are 70 ways to arrange four `(` and four `)`, and 14 of them are balanced.

**Constraints**

- `0 <= n <= 9`
