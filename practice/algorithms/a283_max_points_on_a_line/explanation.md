## Understand the problem

Among `n` distinct points with whole-number coordinates, find the line that passes through the
most of them. A line can have any angle (horizontal, vertical or slanted), and its points can be
anywhere in the list. In Example 1 the winning line holds the 1st, 3rd, 4th and 5th points.

Edge cases worth saying out loud:

- **One point** gives 1 and **two points** give 2: any two points lie on a line.
- **Vertical lines** have no slope (the step in x is 0). Any formula that divides by `dx` needs a
  special case for them.
- **A point can lie on several lines** and counts on each of them.
- **Every point on one line** gives `n`.

## Brute force: the line through every pair

Two points fix a line, so try every pair and count the points on its line. Testing a point
doesn't need division. P is on the line through A with step `(dx, dy)` when the step from A to P
is parallel to `(dx, dy)`, that is when the cross product is zero:

> `(P.x - A.x) * dy == (P.y - A.y) * dx`

That's the slope equation `(P.y - A.y) / (P.x - A.x) == dy / dx` with both denominators multiplied
out, so it works for vertical lines too.

```python
def max_points(points: list[list[int]]) -> int:
    best = min(len(points), 2)
    for i, (x1, y1) in enumerate(points):
        for x2, y2 in points[i + 1 :]:
            dx, dy = x2 - x1, y2 - y1
            on_line = sum(1 for x, y in points if (x - x1) * dy == (y - y1) * dx)
            best = max(best, on_line)
    return best
```

There are about n²/2 pairs and each count is O(n): **O(n³)** time, O(1) space. For 500 points
that's over 60 million checks, several seconds in Python, and the time-limited tests reject it
(as they reject the tighter version that only counts points after the pair). It's still the right
place to [start](#/algo/learn/approach/brute-force-first): it's clearly correct, and it shows the
waste. The line through A and B is tested against every point once for each pair on it, and a
line of 40 points has 780 pairs.

## The key insight: fix a point and group the rest by direction

Take one point A as the anchor. Every line through A is determined by its direction from A, and
two other points B and C are on the same line through A exactly when A→B and A→C point the same
way (or opposite ways). So instead of testing lines, sort the other points into groups by their
direction from A. The largest group, plus A itself, is the best line through A, and one pass with
a [hash map](#/algo/learn/data-structures/hash-maps-and-sets) from direction to count finds it.

Here are the points `[[0, 0], [2, 1], [4, -1], [6, 3], [-2, -1], [1, 3]]` with `(0, 0)` as the
anchor:

```grid
rowlabels: 3 2 1 0 -1
collabels: -2 -1 0 1 2 3 4 5 6
_ _ _ • _ _ _ _ •
_ _ _ _ _ _ _ _ _
_ _ _ _ • _ _ _ _
_ _ A _ _ _ _ _ _
• _ _ _ _ _ • _ _
highlight: 3,2
caption: anchor A = (0, 0): every other point is in some direction from A
---
rowlabels: 3 2 1 0 -1
collabels: -2 -1 0 1 2 3 4 5 6
_ _ _ • _ _ _ _ •
_ _ _ _ _ _ _ _ _
_ _ _ _ • _ _ _ _
_ _ A _ _ _ _ _ _
• _ _ _ _ _ • _ _
highlight: 0,8 2,4 4,0
path: 4,0 3,2 2,4 0,8
caption: (2, 1), (6, 3) and (-2, -1) share a direction: with A, a line of 4
```

Doing this for every anchor finds the best line overall: the best line passes through some point,
and when that point is the anchor, the line's other points form one group. That's n anchors times
n other points: **O(n²)**.

There's one more halving. When `points[i]` is the anchor, look only at the points after it. A
line whose first point in the list is `points[i]` still shows up in full, because all its other
points come later. A later anchor sees only part of a line it's on, but that line was already
counted when its first point was the anchor.

## An exact key for a direction

The tempting key is the slope `dy / dx` as a float. Three things go wrong with it:

- **Vertical lines.** `dx = 0`: Python raises `ZeroDivisionError`. Java and C++ give +∞ or -∞
  depending on the sign of `dy`, which splits one vertical line into two groups.
- **Negative zero.** On a horizontal line, `0 / -3` is `-0.0`. Python and C++ treat it as equal
  to `0.0`, but a Java `HashMap<Double, ...>` doesn't (`Double.equals` tells them apart), so a
  horizontal line splits.
- **Rounding.** A double holds about 16 significant digits. With coordinates up to 10^4, two
  different slopes differ by at least 1 / (2 × 10^4)², and floats keep them apart. With
  coordinates up to 10^8 they don't: 99,999,999 / 100,000,000 and 99,999,998 / 99,999,999 are
  different slopes that round to the same double.

Instead, keep the step as a fraction in lowest terms. Divide `dx` and `dy` by `g = gcd(dx, dy)`,
so `(6, 3)` becomes `(2, 1)`. Then choose one sign: if `dx < 0`, or `dx == 0` and `dy < 0`, flip
both. Now `(-2, -1)` is `(2, 1)` too, every vertical step is `(0, 1)` and every horizontal one
`(1, 0)`. Two steps are parallel exactly when their keys are equal. The anchor `(0, 0)` above:

| point | step (dx, dy) | gcd | reduced | sign fixed: the key |
|---|---|---|---|---|
| (2, 1) | (2, 1) | 1 | (2, 1) | **(2, 1)** |
| (4, -1) | (4, -1) | 1 | (4, -1) | (4, -1) |
| (6, 3) | (6, 3) | 3 | (2, 1) | **(2, 1)** |
| (-2, -1) | (-2, -1) | 1 | (-2, -1) | **(2, 1)** |
| (1, 3) | (1, 3) | 1 | (1, 3) | (1, 3) |

The map ends as `{(2, 1): 3, (4, -1): 1, (1, 3): 1}`, so the best line through `(0, 0)` has
3 + 1 = 4 points. Turning every member of a group into one canonical form is the
[key design](#/algo/learn/patterns/designing-the-key) move from
[Group Anagrams](#/algo/problem/a29_group_anagrams), where the key is the sorted word.

## The solution

```solution
```

**Why it works.** Take the line with the most points, and let `points[i]` be the first of them in
the list. When `i` is the anchor, every other point on that line comes after `i` and has a step
parallel to the line, so they all reduce to the same key, and no point off the line has that key.
That group's count plus one is the line's size. No anchor ever reports more than a real line
holds, so the maximum over the anchors is the answer.

What to watch for:

- **A zero in the gcd.** `gcd(0, dy) = |dy|`, so a vertical step reduces to `(0, ±1)`, and
  `gcd(dx, 0) = |dx|`. `g` is never 0 because no two points are equal.
- **Rounding of negative numbers.** `dx // g` is exact (g divides dx), so Python's floor division
  and C++'s or Java's truncation agree.
- **The key in Java and C++.** Packing the two ints into one 64-bit number hashes faster than a
  string like `"2/1"`. A string or a pair works too.

## Complexity

- **Time: O(n² log C)**, where C = 2 × 10^4 is the largest coordinate difference: n(n - 1)/2
  pairs, each with a gcd (O(log C) steps) and one hash map update (O(1) on average). For 500 points
  that's about 125,000 pairs.
- **Space: O(n)** for the map, which holds at most n - 1 directions and starts empty for each
  anchor.

Nothing much faster is known. Even deciding whether any three of the points are on one line is a
classic problem that is believed to need about n² time.

## Pitfalls and variations

- **No sign fix.** `(1, -1)` and `(-1, 1)` become two keys, and a line with points on both sides
  of its first point is split in two.
- **Forgetting the anchor.** The answer is the group size plus one.
- **One or two points.** No group ever forms with one point, so handle `n <= 2` up front (or start
  `best` at 1).
- **Early exit.** Once `best >= n - i`, no later anchor can find a longer line. It saves time on
  inputs with a long line, not in the worst case.
- **Duplicate points** (allowed in some versions). A copy of the anchor has step `(0, 0)`, which
  has no direction: the gcd is 0. Count the copies separately, and make the best line through the
  anchor `copies + 1 + the largest group`.
- **Are all the points on one line?** Compare every point with the first two using the cross
  product: O(n).
- **The fewest lines that cover every point.** With up to about 10 points, try subsets with a
  bitmask, using the lines through pairs as the candidates.
