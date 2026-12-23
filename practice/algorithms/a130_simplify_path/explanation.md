## Understand the problem

Split the path at every `/` and look at the pieces. Example 2 gives:

| Piece | Meaning | Where we are after it |
|---|---|---|
| `""` | before the first `/`: nothing | `/` |
| `home` | enter `home` | `/home` |
| `ada` | enter `ada` | `/home/ada` |
| `docs` | enter `docs` | `/home/ada/docs` |
| `..` | leave `docs` | `/home/ada` |
| `..` | leave `ada` | `/home` |
| `bob` | enter `bob` | `/home/bob` |
| `.` | stay | `/home/bob` |
| `notes` | enter `notes` | `/home/bob/notes` |

There are only four kinds of piece: **empty** (from `//`, a trailing `/`, or the leading one),
**`.`**, **`..`** and **a name**. Empty pieces and `.` do nothing.

Ask about these before coding (see
[clarify and work examples](#/algo/learn/approach/clarify-and-work-examples)):

- **`..` at the root** stays at the root: `/../a` is `/a`.
- **Names made of dots.** `...`, `.config` and `..x` are ordinary names. Only a piece that is
  exactly `.` or `..` is special.
- **The root on its own.** If everything cancels, the answer is `/`, not an empty string.
- **No trailing slash** in the answer, and no double slashes.

## Brute force: rewrite the string until it stops changing

The tempting first attempt edits the string itself: replace `//` with `/`, delete `/.` pieces,
delete each `/name/..` pair, and repeat until nothing changes. With regular expressions:

```python
import re


def simplify_by_rewriting(path: str) -> str:
    previous = None
    while path != previous:
        previous = path
        path = re.sub(r"/+", "/", path)  # squeeze slashes
        path = re.sub(r"/\.(?=/|$)", "", path)  # drop "." pieces
        path = re.sub(r"/(?!\.\.(?:/|$))[^/]+/\.\.(?=/|$)", "", path)  # "name/.." pairs
        path = re.sub(r"^(?:/\.\.)+(?=/|$)", "", path)  # ".." at the root
    return path.rstrip("/") or "/"
```

Each pass is O(n), but a path that goes deep and climbs back, like `/a/b/c/../../..`, loses only
its innermost pair per pass: removing `c/..` is what makes `b/..` appear. So 4,000 levels take
4,000 passes over the string: **O(n²)**. The patterns are also easy to get wrong: the lookahead
that stops `...` from being treated as `..` is exactly the kind of detail that fails in an
interview.

## The key insight: the path is a walk, and `..` undoes the last step

Read the pieces in order and keep the list of directories from the root down to where you are. A
name adds a directory at the end. `..` removes one, and it is always the one added **most
recently**. Last in, first out: the list is a
[stack](#/algo/learn/data-structures/stacks-and-queues).

```array
label: dirs
direction: vertical
values: home ada docs
pointers: top=2
caption: after "home", "ada", "docs": three pushes
---
label: dirs
direction: vertical
values: home
pointers: top=0
caption: ".." pops docs, the second ".." pops ada
---
label: dirs
direction: vertical
values: home bob notes
pointers: top=2
highlight: 1 2
caption: push bob, skip ".", push notes: the answer is /home/bob/notes
```

Each piece is handled once, in O(1), so nothing is ever rescanned. At the end, the stack read from
bottom to top **is** the canonical path: write a `/` before each name.

The same walk handles the root: a `..` that finds the stack empty is at the root, so it does
nothing. In Example 3, `/../tmp/.../x/..`:

```array
label: parts
values: _ .. tmp ... x ..
highlight: 2 3
dim: 0 1 4 5
caption: "" skipped, ".." at the root ignored, push tmp and ..., x pushed then popped
```

## The solution

```solution
```

**Why it works.** After each piece, `dirs` is exactly the directory reached so far, as names from
the root. A name enters one level down, `..` goes one level up (or stays at the root), and empty
pieces and `.` stay put. Joining the names with single slashes after a leading `/` gives a path
with no `.`, no `..`, no double slash and no trailing slash, which is the canonical form.

What to watch for:

- `part == ".."` and `part != "."` compare whole pieces. `part.startswith(".")` would throw away
  `...` and `.config`.
- `"/" + "/".join(dirs)` returns `"/"` when `dirs` is empty, so the root needs no special case.
- Joining once at the end is linear. Adding to an immutable string with `+=` in a loop, as in
  Java, copies the whole string each time.

## Complexity

- **Time: O(n).** `split` is one pass over the string, each piece is pushed and popped at most
  once, and the join is one more pass.
- **Space: O(n)** for the pieces and the stack.

## Pitfalls and variations

- **Popping an empty stack.** `/..` must give `/`, not an error.
- **Returning `""` for the root.** It happens if you build `"/".join(dirs)` and add the leading
  slash only when there are names.
- **Treating dot-names as special.** `...` and `..hidden` are names.
- **Using the library.** Python's `posixpath.normpath` does almost the same thing, but it keeps a
  leading `//` (POSIX leaves its meaning to the system), and it is not what the interviewer is
  asking for. It's fine to mention it, and to say how it differs.

**Follow-up: a relative path and a current directory.** Start the stack with the current
directory's names and process the relative path the same way. If the result may itself be
relative, a `..` that finds the stack empty is kept as `..` instead of being dropped.

**Follow-up: a sequence of `cd` commands.** Each command is a path: an absolute one resets the
stack, a relative one continues from it. The stack is the shell's current directory.

**Follow-up: symbolic links.** Then the text alone isn't enough: `a/link/..` is not `a` if `link`
points elsewhere. You would resolve each name against the file system as you push it.

The same "undo the most recent step" stack appears in
[Valid Parentheses](#/algo/problem/a27_valid_parentheses) (close the most recent bracket) and
[Evaluate Reverse Polish Notation](#/algo/problem/a126_evaluate_reverse_polish_notation) (combine
the most recent values). See [stacks](#/algo/learn/patterns/stacks-and-monotonic-stacks) for more.
