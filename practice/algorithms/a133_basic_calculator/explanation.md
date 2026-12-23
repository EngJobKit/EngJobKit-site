## Understand the problem

With only `+` and `-`, an expression is a **sum of signed terms**, and a parenthesized group is one
more term. Two rules decide every answer:

- **Left to right.** `7 - 3 + 2` is `(7 - 3) + 2 = 6`. The minus belongs to the 3 alone, so it is
  not `7 - (3 + 2) = 2`.
- **A minus in front of a group flips every sign inside it.** `10 - (4 - (2 + 1))` is
  `10 - 4 + 2 + 1 = 9`: the 4 is under one minus, the 2 and the 1 under two.

Before coding, [clarify](#/algo/learn/approach/clarify-and-work-examples) the grammar and turn
each answer into a test:

| `s` | Value | What it checks |
|---|---|---|
| `"7 - 3 + 2"` | 6 | left to right, not right to left |
| `"2-(5-6)"` | 3 | a minus before a group flips the signs inside |
| `"-8"` | -8 | a unary minus at the start |
| `"1-(-2)"` | 3 | a unary minus right after `(` |
| `"(((7)))"` | 7 | parentheses around a single number |
| `"  123 "` | 123 | spaces, and a number of several digits |

Good questions to ask: can `*` or `/` appear (no), can `+` be unary (no), can the result overflow
(no, it fits in 32 bits), and may I use `eval` (no: writing the evaluator is the whole question).

## Brute force: evaluate the innermost group and write it back

The first `)` closes the innermost group, whose `(` is the last one before it. That group holds
no parentheses, so a simple left-to-right sum evaluates it. Write the value back in its place and
repeat until no parentheses are left:

```python
def calculate(s):
    s = s.replace(" ", "")
    while "(" in s:
        close = s.index(")")
        open_ = s.rindex("(", 0, close)
        s = s[:open_] + str(flat_value(s[open_ + 1 : close])) + s[close + 1 :]
    return flat_value(s)
```

`flat_value` has to cope with runs of signs, because writing back a negative value turns
`"1-(-2)"` into `"1--2"`: every `-` before a number flips its sign. Each rewrite copies the string,
O(n), and there can be about n/2 groups, so this is **O(n²)**.

A second common approach is recursive: at each `(`, scan ahead for the matching `)`, counting
opens and closes, and evaluate the text between them with a recursive call. Each level rescans
everything inside it, so 1,000 nested groups around a long sum cost 1,000 scans of the whole
string: **O(n × depth)**. The large test rejects that one. The rewriting approach is quadratic too,
but its copies run at memory speed, so no test of this size can reliably catch it. An interviewer
still expects one pass.

## The key insight: a group is one more term, so pause the outer sum

**Without parentheses** one pass is enough. Keep three values: `result`, the sum of the terms
finished so far; `sign`, the sign in front of the number being read; and `num`, its digits so far.
A number is finished when an operator (or the end of the string) arrives, and only then is
`sign * num` added to `result`.

**With parentheses**, a `(` starts a term whose value we don't know yet. But we do know everything
about the outside: the sum so far and the sign in front of the group. Those two numbers are all we
need to carry on after the matching `)`. So on `(`, push them and start a fresh sum; on `)`, finish
the inner sum and fold it back in:

> new result = (outer result) + (sign before the group) × (group's value)

Groups inside groups push more pairs, and the group that opened last closes first: last in, first
out, which is a [stack](#/algo/learn/data-structures/stacks-and-queues). It's the same "innermost
first" order as in [Valid Parentheses](#/algo/problem/a27_valid_parentheses), with a saved sum where
that problem saves a bracket.

Here is the stack for `"10 - (4 - (2 + 1))"`. Each `(` pushes the outer `result` and then the sign
before the group:

```array
label: stack
direction: vertical
values: 10 -1
pointers: top=1
caption: at the first "(": result 10, sign -1 are saved, then result = 0
---
label: stack
direction: vertical
values: 10 -1 4 -1
pointers: top=3
caption: at the second "(": result 4, sign -1 are saved, then result = 0
---
label: stack
direction: vertical
values: 10 -1
pointers: top=1
highlight: 0 1
caption: "2 + 1" makes 3. The first ")" pops -1 and 4: result = 4 - 3 = 1
---
label: stack
direction: vertical
values: _
caption: the second ")" pops -1 and 10: result = 10 - 1 = 9
```

A **unary minus** needs no special case. At the start of `s`, or right after `(`, the result so far
is 0, so `-(3 - 5)` reads exactly like `0 - (3 - 5)`. The full trace of Example 3:

| Read | What happens | `result` | `sign` | `num` | Stack |
|---|---|---|---|---|---|
| `-` | add `1 × 0`, sign becomes -1 | 0 | -1 | 0 | |
| `(` | push 0 and -1, start fresh | 0 | 1 | 0 | 0, -1 |
| `3` | a digit | 0 | 1 | 3 | 0, -1 |
| `-` | add `1 × 3`, sign becomes -1 | 3 | -1 | 0 | 0, -1 |
| `5` | a digit | 3 | -1 | 5 | 0, -1 |
| `)` | `3 - 5 = -2`, then `0 + (-1) × (-2) = 2` | 2 | -1 | 0 | |
| `+` | add `-1 × 0`, sign becomes 1 | 2 | 1 | 0 | |
| `1`, `2` | digits | 2 | 1 | 12 | |
| end | add `1 × 12` | **14** | | | |

## The solution

```solution
```

**Why it works.** Each pair on the stack is the context of one open group: the sum of the terms
before it at its own level, and the sign that applies to it. `result` is always the sum of the
finished terms of the innermost open group. When `)` arrives, that group's value is complete, and it
becomes one signed term of the level outside, exactly as a number would. When the loop ends, every
group has been folded in and `result + sign * num` is the whole expression.

What to watch for:

- **Add a number only when it ends**: at `+`, `-`, `)` and after the loop. Adding at every digit
  breaks `"123"`.
- **A space changes nothing.** It can't split a number (the expression is valid, so `"1 2"` never
  appears), so skipping it is enough.
- **After `)`, `num` is 0.** The group's value already went into `result`, so the operator that
  follows adds `sign × 0` and does no harm. Resetting `num` at `)` is what makes that true.
- **Pop in the reverse order of the pushes**: the sign was pushed last, so it comes off first.

## Complexity

- **Time: O(n).** One pass over `s`, with O(1) work per character.
- **Space: O(d)**, where d is the nesting depth: two numbers per open group. That is at most 1,000
  levels here, and O(n) in general, as in `"((((...))))"`.

## Pitfalls and variations

- **Reading `a - b + c` as `a - (b + c)`.** Evaluating right to left, or applying a minus to
  everything after it, gets Example 1 wrong.
- **Single-digit numbers.** `int(c)` per character, with no `num * 10`, breaks on `"10"`.
- **Forgetting the last number.** Nothing after it triggers the addition: `"5"` returns 0.
- **Special-casing the unary minus.** Checking "was the previous token `(` or nothing?" works, but
  it's easy to get wrong after spaces (`"( -3)"`). With `result = 0` and `sign = -1`, it falls out
  of the main loop.
- **Overflow in Java and C++.** The problem promises that values fit in 32 bits, but `long` for the
  running sums is cheap insurance in an interview.
- **Recursion depth.** A recursive-descent parser, one call per `(` that shares an index into the
  string, is also O(n) and a fine answer. But each level of nesting is a stack frame, and deep input
  can overflow it, in Java and C++ especially. An explicit stack has no such limit.

**A stack of signs instead.** Another one-pass solution never saves sums at all. Every number ends up
added to one total, with a sign that is its own sign times the signs of all the groups around it.
Keep a stack of those group signs:

```python
def calculate(self, s: str) -> int:
    signs = [1]  # signs[-1]: the sign that applies to everything in the open group
    total, sign, num = 0, 1, 0
    for c in s:
        if c.isdigit():
            num = num * 10 + int(c)
        elif c in "+-":
            total += sign * num
            num = 0
            sign = signs[-1] * (1 if c == "+" else -1)
        elif c == "(":
            signs.append(sign)  # the group takes the sign in front of it
        elif c == ")":
            total += sign * num
            num = 0
            signs.pop()
    return total + sign * num
```

**Follow-up: `*` and `/`.** Multiplication binds tighter, so a term is no longer a single number:
see [Basic Calculator II](#/algo/problem/a134_basic_calculator_ii), which keeps the last term apart
until it is finished. With `*`, `/` **and** parentheses (often called Basic Calculator III), combine
the two: evaluate each group as a calculator-II expression, either recursively or by pushing that
level's state at `(`. The general tool is the shunting-yard algorithm, with one stack of operators
and one of values, which handles any precedence table.
