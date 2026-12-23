## Understand the problem

A star is a backspace. Typing `s` one character at a time, a letter appears on the screen and a
star erases the last letter still on the screen. Example 1, `"cod*ee**de"`:

| Read | On the screen |
|---|---|
| `c`, `o`, `d` | `cod` |
| `*` | `co` |
| `e`, `e` | `coee` |
| `*` | `coe` |
| `*` | `co` |
| `d`, `e` | `code` |

Cases worth saying out loud:

- **No stars**: the answer is `s` itself.
- **Everything erased**: the answer is the empty string `""` (Example 2).
- **Stars in a row reach further back.** In `"pqr**s"` the second star skips the `r` that is
  already gone and takes `q` (Example 3).
- **The input is always valid**, so a star never meets an empty screen. Ask what should happen if
  it could: ignore the star, or report an error?

## Brute force: delete from the string

Take the stars literally. Find the first star; the character just before it is a letter (nothing
before the first star is a star), so delete both, and repeat until no star is left:

```python
while "*" in s:
    i = s.index("*")
    s = s[: i - 1] + s[i + 1 :]
```

```array
label: s
values: p q r * * s
highlight: 2 3
caption: the first star is at 3: delete it and the r before it
---
label: s
values: p q * s
highlight: 1 2
caption: the next star is now at 2: delete it and q
---
label: s
values: p s
caption: no star left: "ps"
```

Python strings can't be changed, so each deletion builds a new string of almost the same length:
O(n) per star, **O(n²)** in total. The same holds for deleting from a list, which shifts
everything after the deleted item.

## The key insight: build the answer, don't edit the input

Read `s` once from left to right and keep only the letters that are still there. A star always
removes the closest surviving letter to its left, which is the one added **most recently**. Last
in, first out: the survivors are a
[stack](#/algo/learn/data-structures/stacks-and-queues). Push each letter, pop on each star, and
whatever is left on the stack, read from bottom to top, is the answer.

Example 3, `"pqr**s"`:

```array
label: kept
direction: vertical
values: p q r
pointers: top=2
caption: push p, q, r
---
label: kept
direction: vertical
values: p q
pointers: top=1
caption: the first star pops r
---
label: kept
direction: vertical
values: p
pointers: top=0
caption: the second star pops q: the top is always the closest survivor
---
label: kept
direction: vertical
values: p s
pointers: top=1
highlight: 1
caption: push s. The stack, bottom to top, is the answer: "ps"
```

No character is ever moved or copied again, so each step is O(1).

### Why the tests can't time this one

The brute force is quadratic, but in Python each step is a slice, and a slice copies bytes at
memory speed. On 100,000 characters it finishes in about a tenth of a second, faster than a
time limit could safely be set. So the large tests here check only that the answer is right. An
interviewer will still expect the O(n) stack, and will often ask why `s[: i - 1] + s[i + 1 :]` is
O(n): see [Python operations that hide a loop](#/algo/learn/complexity/python-operations-that-hide-a-loop).

## The solution

```solution
```

**Why it works.** After each character, `kept` holds exactly the letters typed so far that no star
has erased, in order. A letter is added at the end. A star erases the closest surviving letter to
its left, which is the last item of `kept`. So at the end, `kept` is the answer.

The Python list is the stack because a string can't be changed: "removing" the last character of a
string means copying the rest into a new one. Java's `StringBuilder` and a C++ `string` can grow
and shrink at the end in O(1), so they serve as the stack and the answer at once.

## Complexity

- **Time: O(n).** One pass, an O(1) push or pop per character, and an O(n) join at the end.
- **Space: O(n)** for the stack, which is also the answer.

## Pitfalls and variations

- **Editing a string inside the loop.** `result = result[:-1]` on every star copies the string
  each time: O(n²) again, just hidden. Keep a list, or a `StringBuilder` in Java.
- **Counting the stars and cutting them off the end.** `"ab*c"` has one star, but the answer is
  `"ac"`, not `"ab"`: a star removes the letter before **it**, not the last letter of the string.
- **Popping an empty stack.** It can't happen with valid input, but say so, and guard it if the
  input isn't promised to be valid.

**From the right, with a counter.** Read `s` backwards and count the stars you have seen but not
used. A letter is erased if the count is positive (use one star), and kept otherwise. This
produces the answer reversed, with O(1) extra space besides it:

```python
def removeStars(self, s: str) -> str:
    pending = 0  # stars seen that haven't erased a letter yet
    kept = []
    for c in reversed(s):
        if c == "*":
            pending += 1
        elif pending:
            pending -= 1  # this letter is erased by a star to its right
        else:
            kept.append(c)
    return "".join(reversed(kept))
```

**In place, with two pointers.** In a language with mutable strings, write the survivors over the
input itself: a write index moves forward on a letter and back on a star, and the answer is the
first `write` characters. That is the stack again, stored in the input. See
[two pointers](#/algo/learn/patterns/two-pointers).

**Follow-up: compare two typed strings**, where `#` is a backspace, in O(1) space. Walk both strings
from the right with the counter above, comparing the letters that survive one at a time.

**Related.** Removing adjacent equal letters until none are left uses the same stack: push a
letter, or pop if it equals the top.
[Valid Parentheses](#/algo/problem/a27_valid_parentheses) and
[Simplify Path](#/algo/problem/a130_simplify_path) also undo the most recent item; see
[stacks](#/algo/learn/patterns/stacks-and-monotonic-stacks).
