**Hint 1.** Taking the smaller of the two numbers below at every step fails on Example 2. A cheap
step now can lead into a region of expensive numbers, so you have to compare whole paths.

**Hint 2.** There are 2^(n - 1) paths, but they share a lot: once a path reaches position
`(i, j)`, the cheapest way to finish from there doesn't depend on how it got there. So define
`best(i, j)` = the cheapest path from `(i, j)` to the bottom row.

**Hint 3.** `best(i, j) = triangle[i][j] + min(best(i + 1, j), best(i + 1, j + 1))`, and on the
last row `best` is the number itself. The answer is `best(0, 0)`. Fill it from the bottom row
upwards and every value you need is already known.

**Hint 4.** Each row of `best` only reads the row below it, so one array of length `n`, started
as a copy of the last row and overwritten from left to right, is enough: O(n²) time, O(n) extra
space.
