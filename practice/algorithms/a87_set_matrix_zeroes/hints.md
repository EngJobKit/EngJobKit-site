**Hint 1.** Clearing rows and columns the moment you find a zero goes wrong: the new zeros look
just like the original ones when the scan reaches them. First find out *which* rows and columns
to clear, then clear them.

**Hint 2.** You don't need to know where each zero is, only which rows and which columns contain
one. Two sets (or two boolean lists of length `m` and `n`) are enough: O(m + n) extra space.

**Hint 3.** For O(1) space, find room inside the matrix for those two lists. Row 0 has a cell for
every column and column 0 has a cell for every row: write a 0 into `matrix[0][c]` to mean "clear
column c", and into `matrix[r][0]` to mean "clear row r".

**Hint 4.** The corner `matrix[0][0]` is in both lists, so it can't answer for row 0 and for column
0 at once. Let it stand for row 0, and remember in a separate variable whether column 0 had a zero
before you start. Clear the inner cells first, then row 0, then column 0, so the markers aren't
wiped while you still need them.
