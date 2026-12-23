**Hint 1.** The direct approach compares every row with every column, element by element. How
many pairs is that, and how long does each comparison take?

**Hint 2.** Comparing rows with columns one pair at a time repeats work: each row is read again
for every column. Could you look a column up among the rows in one step, the way a
[hash map](#/algo/learn/data-structures/hash-maps-and-sets) looks up a number?

**Hint 3.** Use each whole row as a key. In Python, `tuple(row)` is hashable and compares by
value. Count how many times each row occurs, since equal rows each form their own pair.

**Hint 4.** Then build each column as a tuple, top to bottom (`zip(*grid)` gives them all), and
add the count stored for it, or 0 if no row matches. The total is the answer, in O(n²) time.
