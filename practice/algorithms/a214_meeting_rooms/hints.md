**Hint 1.** Two meetings `a` and `b` clash exactly when `a[0] < b[1]` and `b[0] < a[1]`: each
starts before the other ends. Checking every pair answers the question, but that's O(n²) pairs.

**Hint 2.** Lay the meetings out in order of start time. If meeting `b` comes later in that order
than meeting `a`, which of the two conditions in Hint 1 is already guaranteed?

**Hint 3.** Sort by start time. Then a clash, if there is one, always shows up between two
*neighbours* in the sorted order, so one pass comparing each meeting with the one before it is
enough.

**Hint 4.** After sorting, return `False` as soon as `intervals[i][0] < intervals[i - 1][1]`.
Use `<`, not `<=`: a meeting that starts exactly when the previous one ends is fine.
