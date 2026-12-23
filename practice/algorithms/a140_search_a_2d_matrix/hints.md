**Hint 1.** Checking every cell is O(m · n). The two properties say more than "each row is
sorted". Read the rows one after another, left to right, top to bottom: what does that sequence
look like?

**Hint 2.** It is one sorted list of `m · n` values, cut into rows of length `n`. If you could
index that list directly, a plain binary search would find the target in O(log(m · n)).

**Hint 3.** You can, without building it. Position `k` of the imaginary list is in row `k // n`
and column `k % n`.

**Hint 4.** Binary search `k` over `0 .. m * n - 1` with the usual closed-range loop
(`while lo <= hi`), reading each middle value as `matrix[mid // n][mid % n]`. Return `True` on a
match and `False` once the range is empty.
