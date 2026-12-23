**Hint 1.** There are 27 groups to check: 9 rows, 9 columns and 9 boxes. Checking each group
separately works. Can you check all of them in a single pass over the 81 cells instead?

**Hint 2.** "Has this digit appeared in this row before?" is a membership question. Keep one
[set](#/algo/learn/data-structures/hash-maps-and-sets) of digits seen so far per row, per column
and per box.

**Hint 3.** Every cell belongs to exactly one row, one column and one box. Number the boxes 0 to
8, left to right and top to bottom: the cell `(r, c)` is in box `(r // 3) * 3 + c // 3`.

**Hint 4.** For each filled cell, look its digit up in its row's set, its column's set and its
box's set. If it is in any of them, return `False` straight away; otherwise add it to all three.
Skip the `"."` cells.
