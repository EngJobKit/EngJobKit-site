**Hint 1.** Two points fix a line. So the brute force tries the line through every pair and
counts the points on it. You can test whether a point is on a line without dividing:
(x3, y3) is on the line through (x1, y1) and (x2, y2) when
`(x3 - x1) * (y2 - y1) == (y3 - y1) * (x2 - x1)`. That's O(n³).

**Hint 2.** Fix one point A. Every line through A is determined by its direction from A, and two
other points are on the same line through A exactly when they lie in the same direction from it
(or the opposite one). Grouping things by a shared property is what a
[hash map](#/algo/learn/patterns/hashing) does.

**Hint 3.** The direction needs an exact key. A float slope `dy / dx` breaks on vertical lines and
can round two different slopes together. Use the step `(dx, dy)` divided by `gcd(dx, dy)`, then flip
both signs if needed so that `(2, 1)` and `(-2, -1)` get the same key.

**Hint 4.** For each anchor `i`, count the reduced directions to the points after it. The biggest
count plus one (the anchor) is the best line through it, and the answer is the best over all
anchors: O(n²) pairs in all.
