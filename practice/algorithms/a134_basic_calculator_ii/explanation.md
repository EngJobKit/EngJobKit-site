## Understand the problem

Because `*` and `/` bind tighter than `+` and `-`, the expression is a **sum of terms**. The `+`
and `-` signs separate the terms, and each term is a run of numbers joined by `*` and `/`:

```array
label: s
values: 8 - 9 / 2 * 3
highlight: 2..6
caption: two terms: 8, and the run 9 / 2 * 3 that the minus applies to
```

So `8 - 9 / 2 * 3` is `8 + (-12) = -4`. Inside a term, `*` and `/` go left to right, which matters
because integer division loses the fraction: `14 / 3 * 3` is `4 * 3 = 12`, not 14.

Cases worth checking, each a test:

| `s` | Value | What it checks |
|---|---|---|
| `"42"` | 42 | a single number, no operator |
| `" 20 / 3 - 1 "` | 5 | spaces, and division dropping the fraction |
| `"14 / 3 * 3"` | 12 | `*` and `/` left to right |
| `"2 - 3 - 4"` | -5 | `-` left to right too |
| `"1 - 7 / 2"` | -2 | the term is -(7 / 2) = -3, not -4 |
| `"5 - 6 / 7"` | 5 | 6 / 7 is 0, so nothing is subtracted |

## Brute force: do the multiplications in place

Split `s` into tokens, then sweep the list and replace every `a * b` or `a / b` with its value.
What's left holds only `+` and `-`, which one more pass adds up:

```python
i = 1
while i < len(tokens):
    if tokens[i] in "*/":
        a, b = int(tokens[i - 1]), int(tokens[i + 1])
        tokens[i - 1 : i + 2] = [str(a * b if tokens[i] == "*" else a // b)]
    else:
        i += 2
```

It's correct (every number is non-negative while the products are worked out, so `//` is safe
here), but replacing three tokens with one shifts everything after them. With tens of thousands
of `*` and `/` that's **O(n²)**: about a second for the 95,000-character tests. Rewriting the
string itself, or searching from the start for the next `*` each time, costs the same.

## The key insight: a number's fate depends on the operator before it

Read the numbers left to right. When a number is complete, the operator **before** it says what to
do with it:

- after `+` or `-`, it **starts a new term**, with that sign;
- after `*` or `/`, it **changes the term that is still open**.

A [stack](#/algo/learn/data-structures/stacks-and-queues) of terms makes this concrete: push `+num`
or `-num`, or pop the top, combine it with `num`, and push the result. At the end, the answer is the
sum of the stack. For Example 3, `8 - 9 / 2 * 3`:

```array
label: terms
direction: vertical
values: 8
pointers: top=0
caption: 8 comes after an implicit "+": push 8
---
label: terms
direction: vertical
values: 8 -9
pointers: top=1
caption: 9 comes after "-": push -9
---
label: terms
direction: vertical
values: 8 -4
pointers: top=1
highlight: 1
caption: 2 comes after "/": the top becomes -9 / 2 = -4 (toward zero)
---
label: terms
direction: vertical
values: 8 -12
pointers: top=1
highlight: 1
caption: 3 comes after "*": the top becomes -12. The sum is -4
```

The third frame is the classic bug. In Python, `-9 // 2` is **-5**, because `//` rounds down, and
the answer would come out as 8 - 15 = -7. The problem drops the fraction, which rounds toward zero:
divide the absolute value and put the sign back. Java's and C++'s `/` already round toward zero.

### Only the top ever changes

Look at what the stack does: `*` and `/` touch only the top, and `+` and `-` push a new top and
never look at the old one again. Everything below the top is just waiting to be added. So replace
the stack with two numbers: `total`, the sum of the finished terms, and `term`, the open one. When
`+` or `-` starts a new term, the old one is added to `total`. That's the
[running state](#/algo/learn/patterns/running-state-in-one-pass) pattern, and it cuts the space to
O(1).

There's one more detail. A number is complete only when the character after it is an operator, or
the string ends. So the loop acts when it **reaches** an operator, applying the operator stored
from before (`op`, which starts as `+`). Adding a `+` to the end of the string makes the end look
like an operator too, so the last number needs no special case. The trace for
`1 + 2 * 3 - 4 / 2`:

| Reach | `num` | `op` before it | Action | `total` | `term` |
|---|---|---|---|---|---|
| `+` | 1 | `+` | add the old term (0), start term 1 | 0 | 1 |
| `*` | 2 | `+` | add 1, start term 2 | 1 | 2 |
| `-` | 3 | `*` | term = 2 × 3 | 1 | 6 |
| `/` | 4 | `-` | add 6, start term -4 | 7 | -4 |
| end `+` | 2 | `/` | term = -4 / 2 | 7 | -2 |

The answer is `total + term = 5`.

## The solution

```solution
```

**Why it works.** At every operator, `total + term` is the value of everything read so far, where
`term` is still open because a `*` or `/` might extend it. `*` and `/` change only `term`, which
gives them precedence over `+` and `-` and applies them left to right. `+` and `-` close `term`
for good, because nothing to the right can reach back past them.

What to watch for:

- **Apply the previous operator, not the one just read.** When the loop reaches `c`, `num` belongs
  to `op`, and `c` is saved for the next number.
- **Don't split on spaces.** `"3+2*2"` has none. Read character by character and skip spaces.
- **The sentinel `+`** flushes the last number and the last term. Without it, return
  `total + term` after applying `op` once more by hand.

## Complexity

- **Time: O(n).** One pass, O(1) work per character.
- **Space: O(1)** besides the input. The `s + "+"` copy is O(n) in Python, but you can loop over
  indices instead, as the Java version does. The stack version uses O(n) for the terms.

## Pitfalls and variations

- **Rounding down instead of toward zero.** Python's `//` on a negative term (`"1 - 7 / 2"`) gives
  -4 instead of -3. `int(term / num)` also works for 32-bit values, but it goes through a float,
  which loses precision past 2^53. Stay in integers.
- **Evaluating strictly left to right.** `2 + 3 * 4` would become 20.
- **Single-digit numbers.** Build `num` digit by digit: `num * 10 + digit`.
- **Overflow in Java and C++.** The problem promises that values fit in 32 bits, but `long` for
  the running values costs nothing.

**Follow-up: parentheses.** [Basic Calculator](#/algo/problem/a133_basic_calculator) has `+`, `-`
and parentheses. With all four operators *and* parentheses, treat a group as one number: at `(`,
save this level's `total`, `term` and `op` on a stack (or recurse), evaluate the group with the same
loop, and at `)` use its value as `num`.

**Follow-up: more precedence levels.** Exponentiation binds tighter still, and goes right to left.
Each new level adds one more open value to the state, and the general tool is the shunting-yard
algorithm: one stack of values and one of operators, with a precedence table deciding when to pop.
