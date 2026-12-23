**Hint 1.** A traversal that lists only the values loses the shape: `[1, 2]` and `[1, None, 2]`
both have the pre-order `1, 2`. What could you write down at each missing child so that the
shape survives?

**Hint 2.** Write the values in pre-order and a marker such as `#` for every missing child:
`[1, 2]` becomes `1,2,#,#,#` and `[1, None, 2]` becomes `1,#,2,#,#`. Separate the tokens with a
comma, so that `-3` and `10` don't run together into `-310`.

**Hint 3.** To read it back, consume the tokens in the same order they were written. A recursive
`read()` takes the next token: `#` means "no node here"; anything else becomes a node, whose left
subtree is the next `read()` and whose right subtree is the one after that. Keep one shared
position (an iterator or an index) that every call advances.

**Hint 4.** Make both directions O(n): build the string with a list and one `join` (or a
`StringBuilder`), and don't take tokens from the front of a list with `pop(0)`, which shifts
the rest every time. A level-order format with markers, read back with a queue, works just as
well.
