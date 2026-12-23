## Understand the problem

Read row `r` left to right and column `c` top to bottom; if the two sequences are identical,
`(r, c)` is a pair. Count all such pairs, including several pairs that share a row or a column.

Example 2 laid out as the rows and columns, each written as a sequence:

| | Sequence | Equal to |
|---|---|---|
| row 0 | `1 2 1` | columns 0 and 2 |
| row 1 | `2 2 2` | column 1 |
| row 2 | `1 2 1` | columns 0 and 2 |

That is 2 + 1 + 2 = 5 pairs. The duplicates are the point: two equal rows matching two equal
columns give four pairs, not one. Other cases worth a thought: a 1 x 1 grid (its single row and
column are the same cell, so the answer is 1), a grid where every value is the same (every row
equals every column, n² pairs), and a grid with no pairs at all.

## Brute force: compare every row with every column

```python
pairs = 0
for r in range(n):
    for c in range(n):
        if all(grid[r][k] == grid[k][c] for k in range(n)):
            pairs += 1
return pairs
```

There are n² row-column pairs and each comparison reads up to n values, so this is **O(n³)**
time and O(1) space. `all` stops at the first difference, so random grids go faster, but a grid
of equal values makes every comparison run to the end. See
[reading complexity from code](#/algo/learn/complexity/reading-complexity-from-code): three nested
loops over n, one of them hidden inside `all`.

For n = 200 that is 8 million element checks: acceptable, but each row is read again for every
one of the n columns. The interviewer expects you to remove a factor of n.

## The key insight: look the columns up among the rows

The question for each column is "how many rows look exactly like me?". That is a lookup, and
lookups by value are what a [hash map](#/algo/learn/patterns/hashing) does in O(1) on average,
here O(n) to hash a key of n numbers. So:

1. Turn each row into a hashable key (a tuple in Python) and count how many times each key
   occurs.
2. Turn each column into the same kind of key and add its count to the total.

Each row and each column is built and hashed once, O(n) apiece, so the total is O(n²).

On Example 2, the counts after the rows:

```grid
collabels: 0 1 2
rowlabels: 0 1 2
1 2 1
2 2 2
1 2 1
highlight: 0,0 0,1 0,2 2,0 2,1 2,2
caption: rows: (1, 2, 1) appears twice, (2, 2, 2) once
```

| Key | Count |
|---|---|
| `(1, 2, 1)` | 2 |
| `(2, 2, 2)` | 1 |

Then the columns look themselves up:

```grid
collabels: 0 1 2
rowlabels: 0 1 2
1 2 1
2 2 2
1 2 1
highlight: 0,0 1,0 2,0
caption: column 0 is (1, 2, 1): count 2, total 2
---
collabels: 0 1 2
rowlabels: 0 1 2
1 2 1
2 2 2
1 2 1
highlight: 0,1 1,1 2,1
caption: column 1 is (2, 2, 2): count 1, total 3
---
collabels: 0 1 2
rowlabels: 0 1 2
1 2 1
2 2 2
1 2 1
highlight: 0,2 1,2 2,2
caption: column 2 is (1, 2, 1): count 2, total 5
```

Storing counts rather than a set is what handles the duplicates: a column matching a key that
occurred twice forms two pairs.

## The solution

```solution
```

`zip(*grid)` passes the rows to `zip` as separate arguments, so it yields the first element of
every row, then the second, and so on: the columns, already as tuples. `Counter` returns 0 for a
missing key, so columns that match no row add nothing.

Why it is correct: for each column `c`, `row_counts[c]` is the number of rows `r` equal to it,
which is the number of pairs with that column. Summing over all columns counts every pair once.

## Complexity

- **Time: O(n²).** Building and hashing n row keys and n column keys of n values each. The
  dictionary operations are O(1) on average once a key is hashed.
- **Space: O(n²)** for the row keys (in the worst case all rows are different). The columns are
  produced one at a time, but `zip` builds each as a tuple of n.

With n at most 200, the O(n³) brute force finishes in milliseconds when the comparison runs in
compiled code, so the tests can't separate it from this solution by time and check correctness
only. The interviewer still expects the O(n²) hash map, and will ask why it is faster.

## Pitfalls and variations

- **Lists as keys.** A Python list isn't hashable; convert with `tuple(row)`. In Java an `int[]`
  hashes by identity, so two equal rows look different: use a `List<Integer>`, or a string built
  with `Arrays.toString`. In C++ a `vector<int>` works as a `std::map` key.
- **String keys without a separator.** Joining `[1, 11]` and `[11, 1]` with `""` gives `"111"`
  for both, a false match. Use a separator (`"1,11"` and `"11,1"`) or a tuple.
- **A set instead of counts** finds which columns match, but undercounts when rows repeat
  (Example 2 would give 3 instead of 5).
- **Counting only `r == c`.** Row 0 can match column 2 (Example 3).
- **Rolling hashes.** To avoid building keys of n values, hash each row and column to one
  number, such as a polynomial hash, then check candidate matches value by value, since two
  different sequences can share a hash.
- **A trie of rows** is another O(n²) option: insert each row, then walk each column down the
  trie; see [tries](#/algo/learn/data-structures/tries).
- **Group Anagrams** uses the same move, a hashable key that captures "equal" and a dictionary
  from key to group; see [Group Anagrams](#/algo/problem/a29_group_anagrams).
