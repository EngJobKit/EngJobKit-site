## Understand the problem

Instead of tracing puddles, count the water one column at a time. The water standing on bar `i`
rises until it would spill. On its left, it's held by the **tallest** bar there; on its right, by
the tallest bar there. It spills over the lower of the two, so:

> `water[i] = min(tallest bar in 0..i, tallest bar in i..n-1) - height[i]`

Including bar `i` in both ranges means a bar taller than everything around it gets
`height[i] - height[i] = 0`, never a negative amount. The answer is the sum over all bars.

For Example 1, `[3, 0, 1, 0, 4, 1, 2]`:

| Bar | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|---|
| height | 3 | 0 | 1 | 0 | 4 | 1 | 2 |
| tallest on the left (incl.) | 3 | 3 | 3 | 3 | 4 | 4 | 4 |
| tallest on the right (incl.) | 4 | 4 | 4 | 4 | 4 | 2 | 2 |
| water level (the min) | 3 | 3 | 3 | 3 | 4 | 2 | 2 |
| water | 0 | 3 | 2 | 3 | 0 | 1 | 0 |

The total is 9. Bar 2 is a small bump, and the water simply covers it: what holds water in are the
tallest bars on each side, not the nearest ones.

Cases worth saying out loud:

- **One or two bars** hold nothing: there is no bar in between.
- **The two end bars** never hold water: one side is empty.
- **Rising, falling or hill-shaped rows** hold nothing (Example 2).
- **The tallest bar** splits the row: everything to its left is held by it on the right side, and
  everything to its right likewise.
- **Equal tallest bars**, like `[2, 0, 2]`: the water reaches exactly their height.

## Brute force: scan both ways for every bar

The formula, computed directly:

```python
water = 0
for i in range(len(height)):
    left = max(height[: i + 1])  # tallest bar in 0..i
    right = max(height[i:])  # tallest bar in i..n-1
    water += min(left, right) - height[i]
return water
```

Correct, and **O(n²)**: every bar rescans the whole row. For 20,000 bars that's 400 million
reads. But it shows what's repeated: the tallest bar on the left of bar `i + 1` is the tallest on
the left of bar `i`, or bar `i + 1` itself.

## Step 1: remember the tallest bar so far

"The tallest bar in `0..i`" is a running maximum, which one pass from the left computes for every
`i` (the [running state](#/algo/learn/patterns/running-state-in-one-pass) pattern). One pass from
the right does the same for "the tallest in `i..n-1`". With both arrays, each bar's water is one
subtraction:

```grid
collabels: 0 1 2 3 4 5 6
rowlabels: height left right water
3 0 1 0 4 1 2
3 3 3 3 4 4 4
4 4 4 4 4 2 2
0 3 2 3 0 1 0
highlight: 3,1 3,2 3,3 3,5
caption: water = min(left, right) - height, column by column: 9 in all
```

```python
n = len(height)
left_max = height[:]
for i in range(1, n):
    left_max[i] = max(left_max[i - 1], height[i])
right_max = height[:]
for i in range(n - 2, -1, -1):
    right_max[i] = max(right_max[i + 1], height[i])
return sum(min(lo, hi) - h for lo, hi, h in zip(left_max, right_max, height))
```

That's **O(n) time and O(n) space**, and a solid answer. It's the same shape as computing products
from both sides in [prefix sums and products](#/algo/learn/patterns/prefix-sums-and-products). The
follow-up is the space: can you do it with O(1)?

## The key insight: the lower side is already settled

The formula takes the **minimum** of the two maxima. So for a bar, we don't need both maxima
exactly: it's enough to know which one is smaller, and its value.

Walk two pointers inwards, `lo` from the left and `hi` from the right, and keep:

- `left_max`, the tallest bar in `0..lo` (everything `lo` has passed, plus `lo`),
- `right_max`, the tallest bar in `hi..n-1`.

Suppose `left_max < right_max`. Bar `lo`'s tallest bar on the left is exactly `left_max`: all of
those bars have been seen. Its tallest bar on the right is **at least** `right_max`, because
`hi..n-1` is part of its right side, and there may be taller bars between `lo` and `hi` we haven't
seen. Either way, the minimum is `left_max`:

> `water[lo] = left_max - height[lo]`, settled, without knowing the rest.

Add it and move `lo` right. If `left_max >= right_max`, the same argument settles bar `hi` with
`right_max - height[hi]`, and `hi` moves left. Every step settles one bar, so one pass does them
all. This is a [two pointers](#/algo/learn/patterns/two-pointers) walk that always moves the side
with the lower wall, much like [Container With Most Water](#/algo/problem/a109_container_with_most_water).

Example 1, `[3, 0, 1, 0, 4, 1, 2]`:

```array
label: height
values: 3 0 1 0 4 1 2
pointers: lo=0 hi=6
caption: left_max 3, right_max 2: the right is lower. Bar 6: 2 - 2 = 0
---
label: height
values: 3 0 1 0 4 1 2
pointers: lo=0 hi=5
highlight: 5
dim: 6
caption: right_max is still 2 < 3. Bar 5: 2 - 1 = 1, total 1
---
label: height
values: 3 0 1 0 4 1 2
pointers: lo=0 hi=4
dim: 5 6
caption: right_max becomes 4 > 3: now the left is lower. Bar 0: 3 - 3 = 0
---
label: height
values: 3 0 1 0 4 1 2
pointers: lo=1 hi=4
highlight: 1
dim: 0 5 6
caption: left_max 3 < 4. Bar 1: 3 - 0 = 3, total 4
---
label: height
values: 3 0 1 0 4 1 2
pointers: lo=3 hi=4
highlight: 2 3
dim: 0 1 5 6
caption: bar 2: 3 - 1 = 2, then bar 3: 3 - 0 = 3, total 9
---
label: height
values: 3 0 1 0 4 1 2
pointers: lo=4 hi=4
dim: 0 1 2 3 5 6
caption: lo meets hi at the tallest bar, which holds nothing: the answer is 9
```

At bar 5, `right_max` is 2 and the 4 to its left hasn't been seen yet. It doesn't matter: we know
the left side has a 3, so the water over bar 5 spills to the right, at 2.

Why the bar where the pointers meet holds nothing: the pointer standing on a tallest bar never
moves while the other side is lower, so the walk always ends on a tallest bar, and a tallest bar
holds no water.

## Another way: fill by layers with a monotonic stack

The two-pointer walk counts water in vertical columns. A
[monotonic stack](#/algo/learn/patterns/stacks-and-monotonic-stacks) counts it in horizontal
layers instead, which is useful when the bars arrive one at a time from the left. Keep a stack of
bars whose heights go down from bottom to top. When a taller bar arrives, each shorter bar popped
is the floor of a puddle: the new bar is its right wall, the bar below it on the stack its left
wall.

```python
def trap_with_stack(height: list[int]) -> int:
    water = 0
    stack: list[int] = []  # indices; heights go down from bottom to top
    for i, h in enumerate(height):
        while stack and height[stack[-1]] < h:
            floor = height[stack.pop()]
            if not stack:
                break  # no wall on the left: this water runs off
            left = stack[-1]
            level = min(height[left], h)  # the lower wall sets the level
            water += (level - floor) * (i - left - 1)  # a layer between the walls
        stack.append(i)
    return water
```

In Example 1, when the 4 arrives, it fills the layer over bar 3 (1 wide, 1 high), then the layer
from bar 1 to bar 3 above height 1 (3 wide, 2 high). It's O(n) time, since each bar is pushed
and popped once, but O(n) space. The same stack finds the nearest smaller bars in
[Largest Rectangle in Histogram](#/algo/problem/a54_largest_rectangle_in_histogram).

## The solution

```solution
```

**Why it's correct.** Each step adds exactly `water[i]` for the bar it settles, by the argument
above, and each bar is settled once. The last bar, where the pointers meet, is a tallest bar and
holds nothing, so leaving it out loses nothing. With one bar the loop never runs, and the answer is
0.

**What to watch for.** Update the running maximum **before** subtracting, so it includes the bar
itself: then `left_max - height[lo]` is never negative, and a bar taller than everything before it
adds 0 instead of needing its own branch.

## Complexity

- **Time: O(n).** Each step moves `lo` right or `hi` left, so there are n - 1 steps of O(1) work.
- **Space: O(1).** Two pointers, two maxima and the total. The prefix-maximum version uses O(n)
  for its two arrays, and the stack version O(n) for the stack.

## Pitfalls and variations

- **Using the nearest taller bars instead of the tallest.** Water rises over small bumps (bar 2 in
  Example 1): the level is set by the tallest bar on each side.
- **Using the max instead of the min.** Water spills over the **lower** of the two walls.
- **Counting water at the ends.** The first and last bars have nothing on one side. The formula,
  with bar `i` included in both ranges, gives them 0 automatically.
- **Comparing `height[lo]` with `height[hi]` instead of the maxima** also works, if the running
  maximum on the moving side is updated first. Mixing the two versions halfway breaks the argument.
- **Overflow.** At most 19,998 bars hold at most 10^5 each: under 2 × 10^9, which fits in a 32-bit
  `int`, just. Taller bars or more of them need `long` in Java and `long long` in C++.
- **The O(n²) brute force with built-ins.** `max(height[:i + 1])` and `max(height[i:])` look like
  one step each, but each is a loop over up to n bars.
- **Trapping Rain Water II: a 2D height map.** Water on a cell spills through the **lowest** point
  of the wall around it, so work inwards from the border with a min-heap: always expand from the
  lowest boundary cell, which is the 2D version of moving the lower side. O(mn log(mn)).
- **Bars that arrive one at a time.** The stack version works online, left to right; the
  two-pointer version needs the whole row.
- **Which puddles, not how much.** Keep the stack version's layers, or mark each bar's water level
  `min(left_max, right_max)`, and group neighbouring bars with water into puddles.
