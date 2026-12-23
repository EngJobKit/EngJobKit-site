## Understand the problem

A string of parentheses is balanced when its **balance**, the number of `(` minus the number of
`)` so far, never drops below zero while you read it, and is zero at the end. Below zero means a
`)` had nothing to close.

```grid
rowlabels: s balance s balance
( ( ) ( ) )
1 2 1 2 1 0
( ) ) ( ( )
1 0 -1 0 1 0
highlight: 3,2
caption: (()()) stays at 0 or above. ())(() drops to -1 at its third character
```

Both strings have three of each, so counting characters is not enough: the order matters.

How big is the answer? The number of balanced strings with `n` pairs is the n-th **Catalan
number**:

| n | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|---|---|
| balanced strings | 1 | 1 | 2 | 5 | 14 | 42 | 132 | 429 | 1,430 | 4,862 |

It grows by a factor approaching 4 for each extra pair, so the output itself is exponential and no
algorithm can avoid that. The goal is to spend time only on strings that end up in the answer.

Cases worth saying out loud:

- **n = 0**: the empty string is balanced, so the answer is `[""]`, one string, not `[]`.
- **No duplicates**: each balanced string appears once.
- **Any order** is accepted.

## Brute force: write everything, keep what's balanced

Each of the `2n` positions is `(` or `)`, so there are 2²ⁿ = 4ⁿ strings. Check each one with the
balance and keep the good ones:

```python
from itertools import product


def generateParenthesis(self, n: int) -> list[str]:
    out = []
    for chars in product("()", repeat=2 * n):
        balance = 0
        for c in chars:
            balance += 1 if c == "(" else -1
            if balance < 0:
                break
        if balance == 0:
            out.append("".join(chars))
    return out
```

That is **O(n · 4ⁿ)**, and nearly all of it is wasted: at n = 9 it writes 262,144 strings to keep
4,862, fewer than 2%. Half of them start with `)` and are hopeless from their first character.

## The key insight: never write a character that can't be finished

Build the string from left to right and ask, before each character, whether the string could still
become balanced. Only two things can go wrong:

- **Too many `(`.** Once `n` of them are written, another one can never be closed in time.
- **A `)` with nothing open.** That is the balance dropping below zero.

So keep two counts, `opened` and `closed`. Adding `(` is allowed while `opened < n`, and adding `)`
is allowed while `closed < opened`. Any prefix that obeys both rules **can** be finished (add the
remaining `(`, then close everything), so every branch of the search ends in an answer. That is
what makes this [backtracking](#/algo/learn/patterns/backtracking) efficient: the rules prune every
dead end before it is entered.

The whole search for n = 2. Dotted red branches are the ones the rules refuse:

```mermaid
flowchart TD
  R["empty<br/>(0, 0)"] --> A["(<br/>(1, 0)"]
  R -.-> X1[")<br/>nothing open"]:::bad
  A --> B["((<br/>(2, 0)"]
  A --> C["()<br/>(1, 1)"]
  B -.-> X2["(((<br/>more than n"]:::bad
  B --> D["(()<br/>(2, 1)"]
  C -.-> X3["())<br/>nothing open"]:::bad
  C --> F["()(<br/>(2, 1)"]
  D --> E["(())"]:::good
  F --> G["()()"]:::good
```

Each node shows the prefix and its counts `(opened, closed)`. Every path that is allowed reaches
length 4, and the two leaves are the answer.

The prefix lives in one list, `path`, that grows on the way down and shrinks on the way back:
choose, explore, un-choose. For n = 3, going from `((()))` to the next answer:

```array
label: path
values: ( ( ( ) ) )
caption: (3, 3): record "((()))", then pop back up
---
label: path
values: ( ( _ _ _ _
highlight: 0 1
caption: back at "((" (2, 0): "(" was tried, so now try ")"
---
label: path
values: ( ( ) ( ) )
highlight: 2..5
caption: "(()" then "(" is legal again: record "(()())"
```

How much the pruning saves:

| n | balanced strings | strings the brute force writes | calls the backtracking makes |
|---|---|---|---|
| 3 | 5 | 64 | 22 |
| 6 | 132 | 4,096 | 625 |
| 9 | 4,862 | 262,144 | 23,713 |

## The solution

```solution
```

**Why it's correct.** Every recorded string has `n` of each character, and its balance never went
negative because `)` was only added while `closed < opened`: so it is balanced. Every balanced
string is found: each of its prefixes obeys both rules, so the recursion can follow it one
character at a time. And none is found twice: two different strings first differ at some position,
where the recursion took a different branch.

**A bonus.** Trying `(` before `)` produces the strings in sorted order, because `(` comes before
`)` in ASCII.

**About the tests.** They check that the list is right, not how fast it was built. With `n` at most
9 even the brute force finishes in about 50 ms, and a larger `n` would make the answer too big to
store. An interviewer still expects the pruned search and the argument for why it is faster.

## Complexity

- **Time: O(n · Cₙ)**, where Cₙ is the n-th Catalan number, about 4ⁿ / (n^1.5 · √π). Every call
  lies on the path to at least one answer, and each path has `2n + 1` calls, so there are at most
  (2n + 1) · Cₙ calls. Joining each answer costs O(n). Overall that is O(4ⁿ / √n), against
  O(n · 4ⁿ) for the brute force.
- **Space: O(n)** besides the output: the recursion is `2n` calls deep and `path` holds at most
  `2n` characters. The output takes O(n · Cₙ). See [recursion](#/algo/learn/complexity/recursion)
  for how to count calls in a recursion tree.

## Pitfalls and variations

- **`closed < n` instead of `closed < opened`.** That allows `)` with nothing open and produces
  strings like `"())(()"`.
- **Forgetting the `pop`.** Characters from one branch leak into the next, and the strings come
  out too long.
- **Returning `[]` for n = 0.** The empty string is one balanced string.
- **Strings instead of a list.** `backtrack(prefix + "(", ...)` also works and needs no `pop`,
  because each call gets its own new string. It copies the prefix on every call, which is O(n)
  per call instead of O(1), but the order of growth stays the same.

**Follow-up: only count them.** That is the Catalan number, and a recurrence gives it. Every
balanced string has the form `(A)B`, where `A` and `B` are balanced and hold `i` and `n - 1 - i`
pairs, so C(n) = Σ C(i) · C(n − 1 − i) with C(0) = 1. The same split also generates the strings,
with a memo of the lists for each size (see
[one-dimensional DP](#/algo/learn/dynamic-programming/one-dimensional-dp)):

```python
from functools import cache


@cache
def balanced(n: int) -> tuple[str, ...]:
    if n == 0:
        return ("",)
    return tuple(f"({a}){b}" for i in range(n) for a in balanced(i) for b in balanced(n - 1 - i))
```

**Follow-up: several kinds of bracket.** With `()`, `[]` and `{}`, a closing bracket must match the
most recent open one, so the counts are not enough: keep the open brackets on a stack, as in
[Valid Parentheses](#/algo/problem/a27_valid_parentheses), and only allow the closer for the one on
top.

**Related:** checking a string ([Valid Parentheses](#/algo/problem/a27_valid_parentheses)),
listing choices with a rule about what may come next ([Subsets](#/algo/problem/a46_subsets),
[Combination Sum](#/algo/problem/a47_combination_sum)), and the longest balanced substring of a
given string (a stack of positions).
