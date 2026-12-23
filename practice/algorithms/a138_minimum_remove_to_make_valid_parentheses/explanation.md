## Understand the problem

Letters never cause trouble: they stay, and validity depends only on the parentheses. Reading left
to right with a **balance** (+1 for `(`, -1 for `)`), a string is valid when the balance never
drops below 0 and ends at 0.

So the question is which parentheses can't be part of a valid result, and whether removing exactly
those is enough. Some cases to test:

| `s` | One right answer | Why |
|---|---|---|
| `"abc"` | `"abc"` | no parentheses: already valid |
| `")("` | `""` | neither can be matched |
| `"(a(b)c)d)"` | `"(a(b)c)d"` | one `)` too many, at the end |
| `"x(y(z)"` | `"xy(z)"` | one `(` too many; `"x(yz)"` is also right |
| `"()("` | `"()"` | drop the last `(`, not the first: `")("` isn't valid |

The last row shows that *how many* isn't the whole question: removing the first `(` of `"()("`
leaves `")("`, which is the right length but not valid.

## Brute force: try removals, fewest first

Remove 0 parentheses, then every single one, then every pair, and so on, and return the first result
that is valid. With p parentheses that's up to 2^p subsets, each checked in O(n): **O(2^p × n)**.
Searching level by level over strings, removing one character per level, is the same idea. It's the
right tool for the harder problem that wants *every* shortest answer, but here it's hopeless past a
few dozen parentheses.

## The key insight: the balance shows exactly what must go

Two kinds of parenthesis can never be matched:

- **A `)` that arrives when the balance is 0.** Every `(` before it is already paired, so nothing is
  left for it to close. It has to go, and dropping it keeps the balance at 0.
- **A `(` that is still open when the string ends.** Nothing after it closes it.

Removing exactly those makes the string valid, and no valid result can remove fewer. Look at the
prefix that ends at the k-th unmatched `)`: it has k more `)` than its `(` can pair with, so any
valid result removes at least k `)` from it. In the same way, reading from the right, every `(`
left open forces one removal. The greedy choice meets both bounds exactly.

To know **which** `(` are left open, keep their indices on a
[stack](#/algo/learn/data-structures/stacks-and-queues), as in
[Valid Parentheses](#/algo/problem/a27_valid_parentheses): push each `(`, and let each `)` pop the
most recent one. What's on the stack at the end was never closed. Tracing `"a)b(c(d)e"`:

```array
label: s
values: a ) b ( c ( d ) e
pointers: i=1
highlight: 1
caption: ")" at 1 arrives with the stack empty: mark it
---
label: s
values: a ) b ( c ( d ) e
pointers: i=7
dim: 1
highlight: 5 7
caption: ")" at 7 pops 5, the most recent open "(": a pair
---
label: s
values: a ) b ( c ( d ) e
dim: 1 3
caption: the end: 3 is still on the stack, never closed. Mark it too
---
label: result
values: a b c ( d ) e
caption: join the unmarked characters
```

```array
label: open_at
direction: vertical
values: 3 5
pointers: top=1
caption: before i = 7: two "(" open. The ")" at 7 pops 5, leaving 3 for good
```

## The solution

```solution
```

**Why it works.** Every `)` that is kept popped a `(` that came before it, and every `(` that is kept
was popped by a later `)`. So the kept parentheses pair up, and since a `)` always pops the *most
recent* open `(`, the pairs nest and never cross: the result is valid. By the argument above, no
valid result removes fewer, so the result is as short a removal as possible.

What to watch for:

- **Mark first, build once.** Setting a removed character to `""` keeps every index in place, and a
  single `"".join` builds the answer. Deleting inside the loop would shift the indices still on the
  stack.
- **Remove the `(` that are still open,** which are the stack's leftovers, not just any `(`.
- **Letters pass straight through.** They never touch the stack.

## Complexity

- **Time: O(n).** One pass to mark, one join to build.
- **Space: O(n)** for the list of characters and the stack.

## Pitfalls and variations

- **Deleting characters one at a time.** `del chars[i]`, `chars.insert(0, c)`, `s = s[:i] + s[i+1:]`
  or `s.erase(i, 1)` each shift everything after `i`, so they are O(n) apiece and O(n²) overall,
  even though each looks like one step. See
  [Python operations that hide a loop](#/algo/learn/complexity/python-operations-that-hide-a-loop).
  The large tests reject the version that builds the answer with `insert(0, c)`. Deleting from a
  list runs at memory speed and may scrape through, but an interviewer will still ask for the O(n)
  build.
- **String concatenation in Java.** `result += c` copies the string every time. Use a
  `StringBuilder`.
- **Counting without positions.** The balance alone says how many `(` to remove, not which.

**No stack: two passes.** Scan left to right, dropping each `)` that arrives at balance 0. The
balance at the end is the number of `(` left open. Then scan the result right to left and drop that
many `(`, starting from the right: the last ones are always safe to remove, since nothing after
them still needs closing. That's O(n) time with only a counter besides the output.

**Follow-up: only count.** The smallest number of parentheses to *insert* (or remove) to make the
string valid is the number of unmatched `)` plus the number of `(` left open. No stack is needed.

**Follow-up: every shortest answer.** Returning all distinct valid strings with the fewest removals
needs the search from the brute force, pruned with the counts: you know exactly how many `)` and `(`
to remove, so skip any branch that removes more.

**Follow-up: several bracket types.** With `()`, `[]` and `{}` the greedy rule breaks: in `"([)]"`,
the `)` can be matched, but only by giving up the `[]` pair. The fewest removals becomes the longest
valid subsequence, an interval dynamic program over substrings.
