**Hint 1.** Treat the grid as a graph: each cell is joined to its four neighbours. The word can
start at any cell that holds its first letter, so try them all. From a given start, what do you
need to know to decide the next step?

**Hint 2.** Write a helper `search(r, c, k)`: can `word[k:]` be spelled by a walk that starts at
cell `(r, c)`? If the cell doesn't hold `word[k]`, the answer is no at once, and nothing beyond it
needs to be explored.

**Hint 3.** The walk can't use a cell twice, so mark the cells on the current walk. An ordinary
[depth-first search](#/algo/learn/patterns/depth-first-search) marks a cell for good. Is that
right here? A cell that was no use to one walk may be needed by another.

**Hint 4.** This is [backtracking](#/algo/learn/patterns/backtracking): overwrite the cell with
`"#"` (choose), search the four neighbours for `word[k + 1:]` (explore), then put the letter back
(un-choose), whether or not the word was found. The `"#"` never equals a letter, so the check in
Hint 2 also rejects cells in use.
