## Understand the problem

The characters of `s` are laid out down a column, then diagonally up and to the right, then down
again, and the answer reads the picture row by row. Drawing one example by hand is the fastest
way to [understand it](#/algo/learn/approach/clarify-and-work-examples):

```grid
rowlabels: 0 1 2
A _ R _ M
L O I H S
G _ T _ _
caption: "ALGORITHMS" in 3 rows reads "ARM" + "LOIHS" + "GT"
```

| `s` | `numRows` | Answer | Why |
|---|---|---|---|
| `"ALGORITHMS"` | 3 | `"ARMLOIHSGT"` | the picture above |
| `"ABCDEF"` | 2 | `"ACEBDF"` | two rows: even indices, then odd |
| `"HELLO"` | 1 | `"HELLO"` | one row: no zigzag at all |
| `"CAT"` | 5 | `"CAT"` | more rows than characters: one column, read top to bottom |
| `"ABCDE"` | 4 | `"ABCED"` | down A B C D, then E goes back up to row 2 |

The blank cells in the picture don't appear in the output, so the horizontal position of a
character never matters: only its row, and its order within the row, which is its order in `s`.

## Brute force: draw the grid

Simulate the drawing literally: a grid of `numRows` rows, a cursor that moves down, then up and
to the right, and finally a row-by-row read that skips the blanks.

```python
def convert(self, s: str, numRows: int) -> str:
    if numRows == 1:
        return s
    grid = [[""] * len(s) for _ in range(numRows)]  # never more columns than characters
    r = c = 0
    down = True
    for ch in s:
        grid[r][c] = ch
        if r == 0:
            down = True
        elif r == numRows - 1:
            down = False
        if down:
            r += 1
        else:
            r, c = r - 1, c + 1  # the diagonal goes up and to the right
    return "".join("".join(row) for row in grid)
```

It's correct, but the grid holds `numRows × len(s)` cells, almost all blank: **O(n · numRows)**
time and space, a million cells at the limits. With at most 1,000 characters that still runs
quickly, so the tests check correctness only; an interviewer will still ask you to drop the grid.

## The key insight: only the row matters

Since columns don't matter, drop them. Follow just the row index as you walk through `s`: it goes
down to the bottom row, back up to the top, and down again, bouncing between the two.

```array
label: s
values: A L G O R I T H M S
---
label: row
values: 0 1 2 1 0 1 2 1 0 1
caption: the row index bounces between 0 and numRows - 1 = 2
```

Keep one list per row and append each character to its row. Here are the rows filling up:

```grid
rowlabels: 0 1 2
A _ _ _ _
L _ _ _ _
G _ _ _ _
caption: A, L, G go down rows 0 to 2. At the bottom, turn around
---
rowlabels: 0 1 2
A R _ _ _
L O _ _ _
G _ _ _ _
caption: O goes up to row 1, R to row 0. At the top, turn around
---
rowlabels: 0 1 2
A R M _ _
L O I H S
G T _ _ _
caption: after all ten: join the rows, "ARM" + "LOIHS" + "GT"
```

These rows are the grid's rows with the blanks squeezed out, so joining them gives the answer.

```mermaid
flowchart LR
  A["append ch to rows[row]"] --> B{"row is 0 or<br/>the last row?"}
  B -->|"row 0"| D["step = +1 (down)"]
  B -->|"last row"| U["step = -1 (up)"]
  B -->|neither| K["keep step"]
  D --> M["row += step"]
  U --> M
  K --> M
  M --> A
```

## The solution

```solution
```

The direction is decided *after* appending: when the character just placed is on the top or bottom
row, the next one goes the other way. With one row, row 0 is both the top and the bottom, so the
index would step to row 1, which doesn't exist; that's why `numRows == 1` returns early. The early
return for `numRows >= len(s)` isn't needed for correctness (the index never has to turn back up),
but it skips the work.

## Complexity

- **Time: O(n).** Each character is appended once, and the join reads each once.
- **Space: O(n)** for the rows, which together hold every character once. The answer itself is
  n characters, so nothing smaller is possible if you build it.

## Pitfalls and variations

- **`numRows == 1`.** The bouncing index runs off the grid; the formula below would compute a
  cycle of length 0 and fail. Return `s`.
- **Reading the picture by columns** instead of by rows gives back `s`, which is a quick way to
  [test](#/algo/learn/approach/test-it) that the layout itself is right.
- **Building strings with `+=` in Java.** Each `+=` copies the string. Use a `StringBuilder` per
  row.

**Without the row lists: the cycle formula.** A follow-up is to compute the answer directly. The
pattern repeats every `cycle = 2 * numRows - 2` characters (down `numRows - 1` steps, up
`numRows - 1` steps). Row 0 gets the characters at indices `0, cycle, 2·cycle, ...`, the last row
gets `numRows - 1` plus multiples of `cycle`, and every middle row `r` gets two per cycle: index
`k·cycle + r` on the way down and `k·cycle + cycle - r` on the way up. With 4 rows the cycle is 6,
so row 1 holds indices 1, 5 and 7:

```array
label: s
values: Z I G Z A G G I N G
highlight: 1 5 7
caption: row 1 of 4: indices 1 and 6 - 1 = 5 in the first cycle, then 6 + 1 = 7
```

```python
def convert(self, s: str, numRows: int) -> str:
    if numRows == 1:
        return s
    cycle = 2 * numRows - 2
    out = []
    for r in range(numRows):
        for start in range(0, len(s), cycle):
            if start + r < len(s):
                out.append(s[start + r])  # on the way down
            if 0 < r < numRows - 1 and start + cycle - r < len(s):
                out.append(s[start + cycle - r])  # middle rows: on the way back up
    return "".join(out)
```

It's O(n) time with no row lists, only the output. It is easier to get wrong under pressure (the
middle-row condition, the bounds checks), so the simulation is the safer first answer.

- **The inverse** (given the zigzag-read string, recover `s`): run the bounce once to count each
  row's length, cut the input into those rows, then run the bounce again, taking the next character
  from the current row each time.
- **Print the picture itself:** the brute-force grid is exactly that, with spaces for the blanks.
