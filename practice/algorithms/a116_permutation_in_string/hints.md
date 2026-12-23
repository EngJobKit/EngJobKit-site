**Hint 1.** A permutation of `s1` has exactly `len(s1)` letters, so only the substrings of `s2`
of that length can match. How do you test one of them without generating permutations?

**Hint 2.** Two strings are permutations of each other exactly when their letter counts are equal.
Counting every window from scratch costs O(len(s1)) per window. What changes between one window
and the next?

**Hint 3.** Moving the window one step adds `s2[right]` and removes `s2[right - len(s1)]`: a
[fixed-size sliding window](#/algo/learn/patterns/sliding-window). Keep the window's letter counts
up to date with those two changes instead of recounting.

**Hint 4.** To test a window in O(1), borrow the counter from Minimum Window Substring: `need[c]`
is how many more `c`s the window needs, and `missing` is the total still needed. A window of
exactly `len(s1)` letters with `missing == 0` holds all of `s1`'s letters and has room for
nothing else, so it is a permutation.
