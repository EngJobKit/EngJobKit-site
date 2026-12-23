**Hint 1.** Split the path at every `/`. You get names, `.`, `..`, and empty pieces where two
slashes were next to each other or the path ended with a slash. Which pieces change where you
are, and which can simply be skipped?

**Hint 2.** Read the pieces from left to right and keep the list of directories from the root down
to where you are. A name adds one at the end. What does `..` do to that list?

**Hint 3.** `..` removes the directory added most recently: last in, first out, so the list is a
[stack](#/algo/learn/data-structures/stacks-and-queues). Push names, pop on `..` (unless the stack
is empty: that's the root), and skip empty pieces and `.`.

**Hint 4.** Compare pieces with `"."` and `".."` exactly, since `...` and `.config` are names. At
the end, put a `/` before each name. An empty stack must give `"/"`, not `""`.
