## Understand the problem

Strip away the balloons and this is a question about intervals on a line: choose the fewest
points so that every interval contains at least one of them. An arrow at `x` bursts the balloon
`[start, end]` when `start <= x <= end`, ends included, so balloons that only touch, like
`[2, 5]` and `[5, 8]`, can share an arrow at 5.

| `points` | Answer | Why |
|---|---|---|
| `[[0, 1]]` | 1 | one balloon |
| `[[4, 9], [4, 9], [4, 9]]` | 1 | identical balloons share an arrow |
| `[[-3, -1], [4, 5], [0, 2]]` | 3 | no two overlap |
| `[[2, 5], [5, 8], [8, 10]]` | 2 | touching counts: 5 gets the first two |
| `[[1, 10], [2, 3], [4, 5]]` | 2 | the long balloon rides along with either arrow |

Note the range of the values: nearly any 32-bit integer. That changes nothing in Python, but it
decides how Java and C++ code must compare and initialise.

## Brute force

Only the right ends are worth considering as arrow positions: take any arrow and slide it right.
It keeps every balloon it bursts until it reaches the right end of one of them, so stop it there.
So the brute force tries every set of right ends, smallest sets first, until one bursts
everything: O(2^n · n²), fine for ten balloons and hopeless for a hundred.

A smarter search is already close to the answer. Shoot at the smallest right end, throw away the
balloons that arrow bursts, and repeat:

```python
remaining, arrows = list(points), 0
while remaining:
    x = min(end for _, end in remaining)  # the balloon that ends first
    remaining = [b for b in remaining if b[0] > x]  # keep the ones that arrow missed
    arrows += 1
```

That choice is the right one (see below), but rescanning the whole list for every arrow costs
O(n · arrows), which is **O(n²)** when most balloons need their own arrow: about 5 billion
steps for `10^5` balloons.

## The key insight: shoot at the end of the balloon that ends first

Take the balloon `B` that ends first. Some arrow has to burst it, so some arrow is at a position
`x <= B.end`. Move that arrow to exactly `B.end`. It still bursts `B`, and it still bursts every
other balloon it used to: such a balloon starts at or before `x`, so before `B.end`, and like
every balloon it ends at or after `B.end`. So it contains `B.end`.

```intervals
ends first: [2,5]
others: [1,8] [4,6] [3,9]
caption: whatever an arrow left of 5 bursts also contains 5, since nothing ends before 5
```

So there is always a best answer with an arrow at `B.end`, and placing it there can't cost
anything. That arrow bursts every balloon that starts at or before `B.end`. Of the balloons it
misses, take the one that ends first, and repeat the argument. This is a
[greedy](#/algo/learn/patterns/greedy) algorithm with an
[exchange argument](#/algo/learn/patterns/proving-it-the-exchange-argument) behind it.

To make it one pass instead of `n`, sort the balloons by right end once. Then the balloons come
in exactly the order the argument wants: the first one the current arrow misses is the one that
ends first among those left.

```intervals
by end: [1,4] [3,7] [6,9] [8,12]
arrow at 4: [1,4] [3,7]
caption: shoot at the end of [1,4]: it also bursts [3,7], which starts at 3 <= 4
---
by end: [1,4] [3,7] [6,9] [8,12]
arrow at 4: [1,4] [3,7]
arrow at 9: [6,9] [8,12]
caption: [6,9] starts at 6 > 4: missed. Shoot at 9, which also gets [8,12]
```

Why must a balloon later in the order contain the arrow when it starts at or before it? Because it
ends at or after the arrow, the sort guarantees that. So one comparison, `start > arrow`, decides
whether a balloon was missed.

## The solution

```solution
```

**Why it's correct.** Each arrow is placed at the end of the earliest-ending balloon that no arrow
has burst yet, which the exchange argument shows is never worse than any other placement. Every
balloon is checked against the latest arrow: if it starts at or before it, it contains it (it ends
at or after it); if it starts after, it's the earliest-ending balloon still unburst, and the next
arrow goes at its end. Earlier arrows are further left, so a balloon the latest arrow misses can't
be burst by an earlier one either.

Details that matter:

- **`start > arrow`, strictly.** A balloon that starts exactly at the arrow is burst. With `>=`,
  Example 3 needs three arrows.
- **Start from the first balloon**, not a sentinel. In Python, `float("-inf")` works. In Java
  and C++, `Integer.MIN_VALUE` works only because the constraints stop just above it: if a
  balloon could start at `-2^31`, it would test `-2^31 > -2^31`, false, and count as burst by an
  arrow that was never shot. Starting from the first balloon avoids the question.
- **Compare, don't subtract.** In Java, `(a, b) -> a[1] - b[1]` overflows when one end is near
  `2^31 - 1` and the other near `-2^31`, and the sort comes out in the wrong order (one of the
  tests has exactly those ends). Use `Comparator.comparingInt(p -> p[1])` or `Integer.compare`;
  in C++, `a[1] < b[1]`.

## Complexity

- **Time: O(n log n)** for the sort; the pass is O(n).
- **Space: O(n)** for the sorted copy (or O(1) extra when sorting in place, which reorders the
  caller's list).

## Pitfalls and variations

- **Sorting by start and shooting at the first balloon's end.** On `[[1, 10], [2, 3], [4, 5]]`,
  an arrow at 10 seems to cover everything that starts by 10, but it misses `[2, 3]` and
  `[4, 5]`. Sorting by start does work if the arrow moves left whenever a balloon that ends
  sooner joins the group: `arrow = min(arrow, end)`. Sorting by end avoids the special case.

```intervals
by start: [1,10] [2,3] [4,5]
caption: an arrow at 10, the end of the first, misses the two short balloons
```

- **The same greedy as Non-overlapping Intervals.**
  [That problem](#/algo/problem/a17_non_overlapping_intervals) keeps the most intervals with no
  two overlapping, using the same sort by end. The two answers are linked: the fewest arrows
  equals the most balloons you can pick with no two sharing a point, because each of those needs
  its own arrow, and the greedy's arrows each come from one such balloon. The only difference
  is the tie: here touching balloons share a point, so the test is `start > arrow`, not `>=`.
- **Return the positions.** Append `arrow` to a list each time a new one is shot.
- **Balloons in two dimensions** (rectangles, and arrows at points): the greedy doesn't carry
  over, and the general problem is hard. Say so if asked; nobody expects a solution.
- Related: [Merge Intervals](#/algo/problem/a16_merge_intervals) and
  [Meeting Rooms II](#/algo/problem/a215_meeting_rooms_ii). See the
  [intervals pattern](#/algo/learn/patterns/intervals).
