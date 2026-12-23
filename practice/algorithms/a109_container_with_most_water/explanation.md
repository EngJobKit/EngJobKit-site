## Understand the problem

A container is any two walls `i < j`, and it holds

> `min(height[i], height[j])` (the shorter wall caps the water) × `(j - i)` (the distance)

so we want the pair that maximizes that product. The two factors pull against each other: the
widest pair may be short, and the tallest pair may be close together. In Example 1,
`[2, 5, 4, 8, 3, 6]`:

| Walls | Heights | Water level | Width | Water |
|---|---|---|---|---|
| 0 and 5 | 2, 6 | 2 | 5 | 10 |
| 1 and 5 | 5, 6 | 5 | 4 | **20** |
| 3 and 5 | 8, 6 | 6 | 2 | 12 |
| 1 and 3 | 5, 8 | 5 | 2 | 10 |

The walls between the chosen two play no part. That is the difference from
[Trapping Rain Water](#/algo/problem/a110_trapping_rain_water), where every bar holds its own column
of water, and from [Largest Rectangle in Histogram](#/algo/problem/a54_largest_rectangle_in_histogram),
where a short bar in the middle limits the rectangle.

Cases to say out loud:

- **Two walls**: the only container is the answer.
- **A wall of height 0** holds nothing with any partner.
- **All walls equal**: the two ends win, since they are the widest.
- **The tallest walls side by side**, like `[1, 9, 9, 1]`: tall and narrow beats wide and short.

## Brute force: every pair

```python
best = 0
for i in range(len(height)):
    for j in range(i + 1, len(height)):
        best = max(best, min(height[i], height[j]) * (j - i))
return best
```

**O(n²) time**, O(1) space: 5 billion pairs for 100,000 walls. Most of them can be ruled out
without ever being measured.

## The key insight: the shorter wall has already had its best container

Start with the widest container, the first wall and the last, `lo` and `hi`. Say `height[lo]` is the
shorter one. Now consider pairing `lo` with any wall `j` further in, `lo < j < hi`:

- it is **narrower**: `j - lo < hi - lo`;
- it is **no taller**: its water is capped by `min(height[lo], height[j]) <= height[lo]`, and
  `height[lo]` is already the cap now.

So every other container that uses `lo` holds less than the one just measured. Wall `lo` is done:
move `lo` right. If `hi` is the shorter, the same argument retires `hi`. Moving the **taller** wall
instead can never help, because the shorter one still caps the water while the width shrinks.

That gives a [two pointers](#/algo/learn/patterns/two-pointers) walk: measure, then move the pointer
at the shorter wall. On Example 1:

```array
label: height
values: 2 5 4 8 3 6
pointers: lo=0 hi=5
caption: min(2, 6) × 5 = 10, best 10. The 2 is shorter: lo moves
---
label: height
values: 2 5 4 8 3 6
pointers: lo=1 hi=5
highlight: 1 5
dim: 0
caption: min(5, 6) × 4 = 20, best 20. The 5 is shorter: lo moves
---
label: height
values: 2 5 4 8 3 6
pointers: lo=2 hi=5
dim: 0 1
caption: min(4, 6) × 3 = 12. The 4 is shorter: lo moves
---
label: height
values: 2 5 4 8 3 6
pointers: lo=3 hi=5
dim: 0 1 2
caption: min(8, 6) × 2 = 12. Now the 6 is shorter: hi moves
---
label: height
values: 2 5 4 8 3 6
pointers: lo=3 hi=4
dim: 0 1 2 5
caption: min(8, 3) × 1 = 3. hi moves and meets lo: the answer is 20
```

Five measurements instead of fifteen. In the table of every pair (row `lo`, column `hi`), each move
crosses out a whole row or a whole column whose best cell was the one just measured:

```grid
collabels: 0 1 2 3 4 5
rowlabels: 0 1 2 3 4 5
_ 2 4 6 8 10
_ _ 4 10 9 20
_ _ _ 4 6 12
_ _ _ _ 3 12
_ _ _ _ _ 3
_ _ _ _ _ _
path: 0,5 1,5 2,5 3,5 3,4
highlight: 1,5
caption: each skipped cell is no bigger than a measured one in its row or column
```

**Equal heights.** When `height[lo] == height[hi]`, both walls have had their best container (the
argument works for either), so moving either one is safe.

## The solution

```solution
```

The loop runs while `lo < hi`: a container needs two different walls. The width is `hi - lo`, the
distance between the walls, not the number of walls `hi - lo + 1`.

## Complexity

- **Time: O(n).** Each step moves one pointer inwards, so there are n - 1 steps.
- **Space: O(1).** Two indices and the best area.

## Pitfalls and variations

- **Moving the taller wall.** It looks natural (keep the "good" wall), but it can skip the answer:
  on `[1, 8, 6, 9]`, starting at `1` and `9`, moving the 9 retires it after one measurement, and
  the best container, 8 and 9 (8 × 2 = 16), is never measured.
- **Moving both pointers when the heights differ.** That discards the taller wall too early, for
  the same reason.
- **Treating the walls between as obstacles.** This isn't Trapping Rain Water: the walls are
  thin, and only the two chosen ones matter.
- **Width off by one.** Walls 1 and 5 are 4 apart, not 5.
- **Overflow.** The answer is at most 10^4 × 10^5 = 10^9, which fits in a 32-bit `int`. Taller
  walls or more of them need `long` in Java and `long long` in C++.
- **A small speed-up.** After moving `lo`, any wall no taller than the one just left can't do
  better, so you can skip past them in a tight loop. It's the same O(n), only fewer
  multiplications.
- **Why the greedy move is safe.** Each move is a local choice that is never undone, so the
  interviewer will ask why it can't lose the answer. Give the argument above in a sentence: the
  move discards only containers no bigger than one already measured. See
  [greedy](#/algo/learn/patterns/greedy) for the habit of proving a greedy choice.
- **Every bar holds water** (the walls have width and the water fills every gap):
  [Trapping Rain Water](#/algo/problem/a110_trapping_rain_water), solved by the same kind of
  two-pointer walk, moving the lower side.
