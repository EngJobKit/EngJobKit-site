## Understand the problem

In reverse Polish notation (RPN) an operator follows its operands. Each operator works on the two
values just before it, and a value can be a plain number or the result of an earlier operator.
Reading Example 2 token by token:

| Read | Computes | Values not used yet |
|---|---|---|
| `6`, `2` | | 6, 2 |
| `+` | 6 + 2 = 8 | 8 |
| `5`, `3` | | 8, 5, 3 |
| `-` | 5 − 3 = 2 | 8, 2 |
| `*` | 8 × 2 = 16 | 16 |
| `4` | | 16, 4 |
| `/` | 16 ÷ 4 = 4 | 4 |

The expression is the infix `(6 + 2) * (5 - 3) / 4`, but the parentheses aren't needed: the
position of each operator already fixes the order.

Things to settle before coding (see
[clarify and work examples](#/algo/learn/approach/clarify-and-work-examples)):

- **Operand order.** `a b -` is a − b and `a b /` is a ÷ b. `3 10 -` is −7, not 7.
- **Negative numbers are tokens too.** `"-3"` is a number; only the one-character `"-"` is the
  operator.
- **Division truncates toward zero.** `-17 5 /` is −3. Python's `//` gives −4.
- **A single number** is a complete expression: `["42"]` evaluates to 42.

## Brute force: reduce the leftmost operator

Find the leftmost operator. Every token before it is a number, so its two operands are the two
numbers just before it. Replace those three tokens with the value, and repeat until one token is
left.

```array
label: tokens
values: 6 2 + 5 3 - * 4 /
highlight: 0..2
caption: the leftmost operator is +: replace 6 2 + with 8
---
label: tokens
values: 8 5 3 - * 4 /
highlight: 1..3
caption: now it is -: replace 5 3 - with 2
---
label: tokens
values: 8 2 * 4 /
highlight: 0..2
caption: 8 2 * becomes 16
---
label: tokens
values: 16 4 /
highlight: 0..2
caption: 16 4 / becomes 4, the only token left
```

With `apply(op, a, b)` doing one operation:

```python
while len(tokens) > 1:
    i = next(i for i, t in enumerate(tokens) if t in ("+", "-", "*", "/"))
    value = apply(tokens[i], int(tokens[i - 2]), int(tokens[i - 1]))
    tokens[i - 2 : i + 1] = [str(value)]
```

It's correct, but each step scans from the start for an operator and shifts the rest of the list:
O(n) per operator, **O(n²)** in total. The bad case puts every number first, as in
`2 3 4 5 + * -`: the leftmost operator is then always behind all the numbers still waiting. With
20,000 tokens that is about 100 million steps.

## The key insight: the waiting numbers form a stack

Look at what the brute force keeps scanning past: the numbers before the leftmost operator. The
operator always takes the **last two** of them, and its result takes their place at the end. Only
the end of that list ever changes, so it is a
[stack](#/algo/learn/data-structures/stacks-and-queues): push each number as you read it, and on
an operator pop two values and push the result. Nothing is scanned twice.

Example 2 again, with the stack instead of the list:

```array
label: stack
direction: vertical
values: 6 2
pointers: top=1
caption: read 6 and 2: both wait
---
label: stack
direction: vertical
values: 8
pointers: top=0
highlight: 0
caption: read +: pop 2 (right), pop 6 (left), push 6 + 2 = 8
---
label: stack
direction: vertical
values: 8 5 3
pointers: top=2
caption: read 5 and 3: push both
---
label: stack
direction: vertical
values: 8 2
pointers: top=1
highlight: 1
caption: read -: pop 3 (right), pop 5 (left), push 5 - 3 = 2
---
label: stack
direction: vertical
values: 16
pointers: top=0
highlight: 0
caption: read *: push 8 × 2 = 16. Then 4 and / leave 16 / 4 = 4
```

The **first** value popped is the **right** operand, because it was pushed last. That only matters
for `-` and `/`, which is exactly why the tests check them.

Another way to see it: RPN is the expression tree read in post-order (left subtree, right subtree,
then the operator; see [tree traversals](#/algo/learn/data-structures/tree-traversals)). The stack
holds the values of the subtrees finished so far, and each operator joins the last two into one.

```mermaid
flowchart TD
  D(("#nbsp;÷#nbsp;")) --> M(("#nbsp;×#nbsp;"))
  D --> F(("#nbsp;4#nbsp;"))
  M --> P(("#nbsp;+#nbsp;"))
  M --> S(("#nbsp;−#nbsp;"))
  P --> A(("#nbsp;6#nbsp;"))
  P --> B(("#nbsp;2#nbsp;"))
  S --> C(("#nbsp;5#nbsp;"))
  S --> E(("#nbsp;3#nbsp;"))
```

### Division toward zero

Python's `//` rounds **down**, toward minus infinity. For a negative quotient that is one less than
truncating:

| a | b | a ÷ b | truncated (wanted) | Python `a // b` |
|---|---|---|---|---|
| 7 | 2 | 3.5 | 3 | 3 |
| −7 | 2 | −3.5 | −3 | **−4** |
| 7 | −2 | −3.5 | −3 | **−4** |
| −7 | −2 | 3.5 | 3 | 3 |
| −12 | 4 | −3 | −3 | −3 |

Java and C++ integer division already truncates, so `a / b` is right there. In Python, either
divide the absolute values and put the sign back (what the solution does), or write `int(a / b)`.
The second goes through a float. It is exact for 32-bit values, but for integers beyond 2⁵³ a
float can't hold them, so the integer version is the one that is always right.

## The solution

```solution
```

**Why it works.** After each token, the stack holds the values of the complete sub-expressions read
so far that no operator has used yet, oldest at the bottom. An operator's operands are the two
sub-expressions that end just before it, which are the top two entries. Its result is a new
complete sub-expression, so it goes back on top. A valid expression is one complete
sub-expression, so one value is left at the end.

What to watch for:

- `token not in ("+", "-", "*", "/")` compares whole strings, so `"-6"` is read as a number.
- `b` is popped before `a`. Writing `stack.append(stack.pop() - stack.pop())` computes b − a,
  because Python evaluates the left `pop()` first.
- `int(token)` handles the minus sign itself.

## Complexity

- **Time: O(n).** Each token is handled once: a push for a number, two pops and a push for an
  operator, all O(1).
- **Space: O(n).** When every number comes first, about n / 2 values wait on the stack.

## Pitfalls and variations

- **Floor division.** `a // b` passes every test with positive operands and fails on −17 ÷ 5.
  Say out loud that you are handling it.
- **Spotting numbers with `isdigit()` or the first character.** `"-6".isdigit()` is `False` and
  `"-6"[0]` is `"-"`, so both treat a negative number as an operator.
- **Swapped operands** for `-` and `/`, as above.
- **Overflow in Java and C++.** The constraints keep every value inside 32 bits. Without that
  promise, use `long`, and remember that the smallest `int` divided by −1 overflows.
- **Invalid input.** Ask what to do if it can happen. An operator that finds fewer than two values
  on the stack, or more than one value left at the end, means the expression was malformed.

**Follow-up: prefix (Polish) notation**, where the operator comes first: `- 7 * 2 3`. Read the
tokens from right to left with the same stack. The first value popped is then the **left**
operand.

**Follow-up: infix input**, like `3 + 2 * (4 - 1)`. Dijkstra's shunting-yard algorithm converts it
to RPN with a second stack that holds operators until an operator of lower precedence, or a closing
parenthesis, sends them to the output. You can then evaluate the RPN with this solution, or do both
in one pass with two stacks, one for values and one for operators.

**Follow-up: build the expression tree.** Run the same loop, but push nodes instead of numbers: an
operator pops two nodes and pushes a new node with them as its children.

This is the same "most recent unfinished thing" idea as
[Valid Parentheses](#/algo/problem/a27_valid_parentheses), with values instead of brackets. See
[stacks](#/algo/learn/patterns/stacks-and-monotonic-stacks) for more problems of this shape.
