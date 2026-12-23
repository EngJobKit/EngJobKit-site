**Hint 1.** Without wildcards, one counter of unmatched `(` decides it, as in
[Valid Parentheses](#/algo/problem/a27_valid_parentheses) with one bracket type. Trying all three
choices for every `*` is exponential, and memoizing on (index, open count) is O(n²). Can you
track every possible open count at once?

**Hint 2.** After each character, write down the set of open counts that some choice of the
wildcards so far could give. A `(` adds 1 to each, a `)` subtracts 1 (and a count can't go below
0), and a `*` turns each count `c` into `c - 1`, `c` and `c + 1`. What shape does the set have?

**Hint 3.** It never has gaps: it is always a range `lo..hi`. So two numbers replace the whole
set. `lo` is the count if every `*` closes when it can; `hi` is the count if every `*` opens.

**Hint 4.** For `(`: `lo += 1`, `hi += 1`. For `)`: both `-= 1`. For `*`: `lo -= 1`, `hi += 1`.
If `hi < 0`, even opening every wildcard can't save it: return `False`. Then clamp `lo` at 0.
At the end the string can be balanced exactly when `lo == 0`.
