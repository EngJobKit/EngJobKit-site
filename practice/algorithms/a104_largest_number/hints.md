**Hint 1.** Sorting the numbers by value fails (`[9, 10]` must give "910", not "109"), and so does
sorting their digit strings in reverse alphabetical order (`[83, 8]` must give "883", not "838").
Trying every order is n!: far too many.

**Hint 2.** Look at just two pieces, `a` and `b`, as strings. Which one should come first? Write
them both ways and compare: `a + b` against `b + a`. The two strings have the same length, so the
larger string is the larger number.

**Hint 3.** That pairwise rule is a consistent ordering (it's transitive), so you can sort by it.
In Python, wrap a comparison function with `functools.cmp_to_key`; in Java and C++, pass it to the
sort as a comparator.

**Hint 4.** After sorting best first, join the pieces. One edge case: if the first piece is "0",
every piece is "0", and the answer is `"0"`, not `"000"`.
