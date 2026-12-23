## Understand the problem

Each string is a sequence of keystrokes, and we compare the texts they produce, not the
keystrokes. Two rules: `#` deletes the character before it, and `#` on an empty text does nothing.

| `s` | `t` | Texts | Answer |
|---|---|---|---|
| `"cat#r"` | `"car"` | `car`, `car` | True |
| `"go##od"` | `"o#d"` | `od`, `d` | False |
| `"#a#"` | `"b##"` | empty, empty | True |
| `"ab#"` | `"a"` | `a`, `a` | True |
| `"a#b"` | `"b#a"` | `b`, `a` | False |

The raw lengths say nothing (`"ab#"` and `"a"` are equal), and the extra backspaces in `"b##"` must
not count against anything: there is nothing to delete.

## Brute force: type both texts with a stack

A stack is exactly a text box with the cursor at the end: typing pushes, backspace pops.

```python
def typed(keys: str) -> list[str]:
    text = []
    for ch in keys:
        if ch != "#":
            text.append(ch)
        elif text:  # backspace in an empty box does nothing
            text.pop()
    return text


return typed(s) == typed(t)
```

This is **O(n + m) time and O(n + m) space** (see
[stacks](#/algo/learn/data-structures/stacks-and-queues)), and it passes the tests: both
solutions are linear, so no time limit can tell them apart. The follow-up is about space: compare
the texts without building them.

One version is slow: building the text as an immutable string, `text = text[:-1]` on each
backspace and `text += ch` otherwise. Each step can copy the whole text, which is O(n²) in the
worst case, in Java especially.

## The key insight: read from the right

From the left, you can't know whether a letter survives until you've read everything after it: a
later `#` may delete it. From the **right**, you always know. Keep a count `skip` of backspaces
seen but not yet used:

- `#`: one more backspace is pending, `skip += 1`.
- a letter while `skip > 0`: a later `#` deletes it, so `skip -= 1` and move on.
- a letter while `skip == 0`: nothing deletes it. It's the next character of the final text,
  counting from the end.

So walk both strings backwards with [two pointers](#/algo/learn/patterns/two-pointers), one each.
Move each pointer to its string's next surviving letter, compare the two, and step both past them.
Here `s = "xa#b"` and `t = "xc##xb"`, which both type `xb`:

```array
label: s
values: x a # b
pointers: i=3
highlight: 3
caption: s: no backspace after the b, so it survives
---
label: t
values: x c # # x b
pointers: j=5
highlight: 5
caption: t: the b survives too. b = b, both pointers step left
---
label: s
values: x a # b
pointers: i=0
highlight: 0
dim: 1 2
caption: s: the # makes skip 1, which deletes the a. Next survivor: x
---
label: t
values: x c # # x b
pointers: j=4
highlight: 4
caption: t: x survives. x = x, both pointers step left
---
label: t
values: x c # # x b
dim: 0 1 2 3
caption: t: two #s delete the c and the x. Neither string has a letter left: True
```

The pending backspaces of one string have nothing to do with the other's, so each pointer keeps its
own `skip`. And because every survivor is compared as soon as it's found, we never store a text.

## The solution

```solution
```

`_last_kept` does the backwards walk for one string: it returns the index of the next surviving
letter at or before `k`, or -1 if none is left. The main loop compares survivors in pairs, so the
texts are compared from their last letter to their first.

**When one string runs out.** If one side has no survivor left, the texts are equal only if the
other side has none left either. Returning `i < 0 and j < 0` covers that: `"a"` against `"ba"`
matches the `a`s, then finds `b` against nothing, and returns False.

## Complexity

- **Time: O(n + m).** Each pointer only moves left, and each index is visited once, inside
  `_last_kept` or by the step after a match.
- **Space: O(1).** Two indices and a counter. The stack version needed O(n + m).

## Pitfalls and variations

- **Popping an empty stack** on a leading `#`. In Python that raises `IndexError`; in Java,
  `ArrayDeque.pop` throws. Check first: backspace on an empty box does nothing.
- **One shared `skip` counter for both strings.** Backspaces in `s` don't delete letters in `t`.
- **Comparing raw lengths first.** `"ab#"` and `"a"` differ in length but type the same text.
- **Text that arrives as a stream**, left to right, can't be read backwards: there you need the
  stack (or two, for an editor with a movable cursor: the letters left and right of it).
- **Removing adjacent duplicates** (`"abbaca"` → `"ca"`) is the same stack: a letter equal to the
  top pops it instead of being pushed.
- **Other keys.** A key that deletes the previous word, or an undo key, changes what each keystroke
  does to the stack, not the idea.
