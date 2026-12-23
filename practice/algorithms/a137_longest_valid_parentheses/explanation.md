## Understand the problem

A substring is valid when, reading it left to right, the **balance** (+1 for `(`, -1 for `)`)
never drops below 0 and ends at exactly 0. We want the longest such run.

Two facts shape every solution:

- **Valid pieces side by side join.** `()` followed by `(())` is `()(())`, valid and 6 long. So the
  answer isn't the largest single matched pair, but the longest stretch of matched characters.
- **An unmatched character splits the string.** A `)` with no partner, or a `(` that is never
  closed, can't be inside any valid substring. In `"()(()"`, the `(` at index 2 is never closed,
  so the two `()` pieces stay apart and the answer is 2.

Example 2, `")(()())("`, marked up:

```array
label: s
values: ) ( ( ) ( ) ) (
highlight: 1..6
dim: 0 7
caption: index 0 has no partner, nor does index 7; everything between is matched
```

Edge cases worth testing:

| `s` | Answer | Why |
|---|---|---|
| `""` | 0 | nothing at all |
| `")("` | 0 | both characters unmatched |
| `"()(())"` | 6 | pieces side by side join |
| `"((()"` | 2 | unmatched `(` at the start: a left-to-right count never returns to 0 |
| `"())()"` | 2 | an unmatched `)` splits two pieces |

## Brute force: grow every start

Checking every substring for validity is O(n³). Better, fix the start and extend it one character
at a time with a running balance: each time the balance is 0, the substring so far is valid, and
once it goes negative no longer substring from this start can be.

```python
best = 0
for start in range(len(s)):
    balance = 0
    for end in range(start, len(s)):
        balance += 1 if s[end] == "(" else -1
        if balance < 0:
            break
        if balance == 0:
            best = max(best, end - start + 1)
```

That's **O(n²)**. The early exit doesn't save it: on `"(((...)))"` or a long run of `(`, the balance
never goes negative and every start scans to the end. For 30,000 characters that's about 450
million steps. Following the [brute force first](#/algo/learn/approach/brute-force-first) advice,
it's still worth saying out loud: it defines the answer, and it tests the fast version.

## The key insight: a stack of indices knows where the run starts

[Valid Parentheses](#/algo/problem/a27_valid_parentheses) matches each `)` with the `(` on top of a
stack. Do the same, but push **indices**. When `)` at index `i` pops its partner, everything
between the new top of the stack and `i` is matched: the new top is the nearest position to the
left that is *not* part of a pair. So the longest valid substring ending at `i` has length
`i - top`.

What sits on the stack?

- Indices of `(` still waiting for a partner. An unclosed `(` stays there for good and blocks runs
  from joining across it, as in `"()(()"`.
- At the bottom, a **wall**: the index of the latest `)` that had no partner. It starts as -1, an
  imaginary wall just before the string. When a `)` pops the wall itself, nothing was open, so that
  `)` has no partner and becomes the new wall.

Example 2, `")(()())("`. The string, with `i` and the index on top of the stack after the pop:

```array
label: s
values: ) ( ( ) ( ) ) (
pointers: top=1 i=3
highlight: 2 3
caption: i = 3 pops 2; the top is 1 (an open "("): length 3 - 1 = 2
---
label: s
values: ) ( ( ) ( ) ) (
pointers: top=1 i=5
highlight: 2..5
caption: i = 5 pops 4; the top is still 1: length 5 - 1 = 4, two pieces joined
---
label: s
values: ) ( ( ) ( ) ) (
pointers: top=0 i=6
highlight: 1..6
caption: i = 6 pops 1; the top is the wall at 0: length 6 - 0 = 6
```

And the stack itself at those moments (index 0 became the wall at the very first step, when its
`)` popped the -1):

```array
label: stack
direction: vertical
values: 0 1
pointers: top=1
caption: after i = 3 (and again after i = 5): the wall 0, then the open "(" at 1
---
label: stack
direction: vertical
values: 0
pointers: top=0
caption: after i = 6: only the wall. Then i = 7 pushes 7, which is never closed
```

## The solution

```solution
```

**Why it works.** The stack always holds, from the bottom: the latest position that no valid
substring can cross (the last unmatched `)`, or -1), and then the `(` that are still open, in order.
Every character after the top is matched within the stretch since then. So when a `)` closes a pair
and the top becomes `t`, the substring `s[t + 1 .. i]` is valid, and it is the longest valid one
ending at `i`: extending it further left would include `s[t]`, which is either an unmatched `)` or
a `(` that is still open at `i`. The longest valid substring overall ends somewhere, so taking the
best over all `i` finds it.

What to watch for:

- **Push before you measure.** After popping, if the stack is empty, push `i` as the new wall. If
  you measure first, `stack[-1]` fails on an empty stack.
- **Start with -1, not an empty stack.** It's what makes a run that starts at index 0 measure as
  `i - (-1) = i + 1`.
- **Don't count pairs.** Counting matched pairs gives 3 pairs, 6 characters, for `"()(()()"`, but the
  answer is 4: the open `(` at index 2 splits them.

## Complexity

- **Time: O(n).** Each index is pushed at most once and popped at most once.
- **Space: O(n).** A string of `(` puts every index on the stack.

## Pitfalls and variations

- **A single left-to-right counter.** Counting `(` and `)` and resetting when `)` gets ahead finds
  runs that end with equal counts, but misses the `()` in `"((()"`, where there's always an extra
  `(`. That's why the counting solution needs a second pass.
- **Only extending, never joining.** Code that records the length of each matched pair, without
  connecting pieces next to each other, gets 4 for `"()(())"` instead of 6.

**O(1) space: two counting passes.** Scan left to right with counts of `(` and `)`. Equal counts
mean the run since the last reset is valid; more `)` than `(` means no run can continue, so reset.
This misses runs with an unclosed `(` before them, so scan again right to left with the roles of
the two characters swapped:

```python
def longestValidParentheses(self, s: str) -> int:
    best = 0
    for text, opener in ((s, "("), (s[::-1], ")")):
        opened = closed = 0
        for c in text:
            if c == opener:
                opened += 1
            else:
                closed += 1
            if opened == closed:
                best = max(best, 2 * closed)
            elif closed > opened:
                opened = closed = 0
    return best
```

**Dynamic programming.** Let `dp[i]` be the length of the longest valid substring that *ends* at
`i` (0 when `s[i]` is `(`). For a `)` at `i`, look just before the run that ends at `i - 1`: at
`j = i - dp[i - 1] - 1`. If `s[j]` is `(`, it pairs with `s[i]`, so `dp[i] = dp[i - 1] + 2`, plus
`dp[j - 1]` for a valid run right before `j` that now joins on. It's the same O(n) time and space as
the stack, and a good example of [one-dimensional DP](#/algo/learn/dynamic-programming/one-dimensional-dp)
where the state is "the best answer ending here".

**Follow-ups.** Return the substring itself (remember the start along with the best length); count
how many valid substrings there are; or allow several bracket types, which needs the stack to hold
both the index and the bracket, since counting no longer works.
