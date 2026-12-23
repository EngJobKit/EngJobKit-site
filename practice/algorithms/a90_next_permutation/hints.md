**Hint 1.** Think of counting: to get the next number after 1299 you change the rightmost digit
that can still grow and reset everything after it. Which part of `nums`, read from the right,
can't be made any larger?

**Hint 2.** A suffix that never increases (like `7, 6, 5, 3, 1`) is already the largest
arrangement of its values. Find the longest such suffix. The value just before it, the first
value from the right that is smaller than its right neighbour, is the one that has to change. If
there isn't one, the whole list is the largest permutation.

**Hint 3.** Replace that value with the smallest value in the suffix that is larger than it, so
the increase is as small as possible. Because the suffix is in decreasing order, the rightmost
value larger than it is the one you want; swap the two.

**Hint 4.** After the swap the suffix is still in decreasing order. The next permutation needs it
as small as possible, in increasing order, so reverse it: O(n), no sort needed. When there was no
pivot, reversing the whole list gives the smallest permutation, the wrap-round.
