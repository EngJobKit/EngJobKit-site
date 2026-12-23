## Understand the problem

Each child gets at least one candy, and a child rated higher than a neighbor must get more than
that neighbor. We want the smallest total. Two details decide most wrong answers:

- **Only strictly higher ratings count.** Equal neighbors impose nothing, so two children rated 5
  side by side may get different amounts (Example 3), and neither needs more than the other.
- **The rule looks both ways.** A child on a peak must beat the neighbor on each side, so its
  amount depends on the slope to its left *and* the slope to its right.

| `ratings` | Candy | Total | Why |
|---|---|---|---|
| `[2, 4, 3, 1]` | `[1, 3, 2, 1]` | 7 | the peak must beat the 2 to its right |
| `[3, 3, 3]` | `[1, 1, 1]` | 3 | equal ratings ask for nothing |
| `[1, 3, 5, 5, 2]` | `[1, 2, 3, 2, 1]` | 9 | the two 5s each beat only their lower neighbor |
| `[5, 4, 3, 2, 1]` | `[5, 4, 3, 2, 1]` | 15 | a falling run counts down to 1 at the bottom |
| `[1, 3, 4, 3, 2, 1]` | `[1, 2, 4, 3, 2, 1]` | 13 | the peak needs 4 because of the longer descent |

## Brute force: fix broken rules until none are left

Start everyone at 1. Sweep the row, and whenever a child is rated higher than a neighbor but
doesn't have more candy, raise it to one more than that neighbor. Repeat until a sweep changes
nothing.

```python
def candy(self, ratings: list[int]) -> int:
    n = len(ratings)
    candies = [1] * n
    changed = True
    while changed:
        changed = False
        for i in range(n):
            for j in (i - 1, i + 1):
                if 0 <= j < n and ratings[i] > ratings[j] and candies[i] <= candies[j]:
                    candies[i] = candies[j] + 1
                    changed = True
    return sum(candies)
```

It is correct, and the reason is worth keeping: **every raise is forced.** Compare the current
amounts with any valid handout. At the start, everyone has 1, which is no more than any valid
handout gives. When child `i` is raised to `candies[j] + 1`, a valid handout gives `i` more than
`j`, and `j` at least `candies[j]`, so it gives `i` at least `candies[j] + 1` too. The amounts
never pass any valid handout, so when the sweeps stop, the handout is valid and as small as
possible.

The problem is speed. A sweep left to right carries a falling run's values only one step up the
run, so `[4, 3, 2, 1]` needs a sweep per child:

```array
label: sweep 0
values: 1 1 1 1
---
label: sweep 1
values: 2 2 2 1
highlight: 2..3
caption: only the bottom pair is settled
---
label: sweep 2
values: 3 3 2 1
highlight: 1..3
---
label: sweep 3
values: 4 3 2 1
highlight: 0..3
caption: one sweep per child on a falling run
```

That is up to n sweeps of n children: **O(n²)**, about 12 million steps for 5,000 falling
ratings, which takes Python several seconds.

## The key insight: split the rule into a left rule and a right rule

The two-sided rule is really two one-sided rules:

- **Left rule:** if `ratings[i] > ratings[i - 1]`, then child `i` gets more than child `i - 1`.
- **Right rule:** if `ratings[i] > ratings[i + 1]`, then child `i` gets more than child `i + 1`.

Each one alone is easy, because it only points one way. For the left rule, walk left to right:
on a rising step give one more than the child before, otherwise 1. Call that `left[i]`: it is
the length of the rising run that ends at `i`. Walking right to left the same way gives
`right[i]`, the length of the falling run that starts at `i`.

Both are **lower bounds** for any valid handout. A rising run of length `k` ending at child `i`
forces `1 < 2 < ... < k` along it, so child `i` needs at least `left[i]`; the same goes for
`right[i]` on a falling run. So every child needs at least `max(left[i], right[i])`.

And handing out exactly `max(left[i], right[i])` is **valid**. Take a rising step, where
`ratings[i] > ratings[i - 1]`. Child `i - 1` isn't higher than child `i`, so `right[i - 1] = 1`,
and its amount is just `left[i - 1]`. Child `i` gets at least `left[i] = left[i - 1] + 1`, which
is more. A falling step works the same way from the other side, and equal neighbors need
nothing.

A handout that gives every child its lower bound, and is valid, is the smallest possible. That is
the greedy argument: give each child the least it could ever get, then check that those least
amounts happen to fit together.

On `[1, 3, 4, 3, 2, 1, 2, 2]`:

```grid
collabels: 0 1 2 3 4 5 6 7
rowlabels: ratings left right candy
1 3 4 3 2 1 2 2
1 2 3 1 1 1 2 1
1 1 4 3 2 1 1 1
1 2 4 3 2 1 2 1
highlight: 2,2 3,2 3,6 3,7
caption: the peak takes 4 from the right pass; the equal 2s at the end restart at 1
```

The candy row follows the slopes of the ratings. Every valley gets 1, every peak gets the length
of its longer slope, and an equal pair restarts the count:

```mermaid
xychart-beta
  title "Ratings (bars) and candy (line)"
  x-axis "child" ["0", "1", "2", "3", "4", "5", "6", "7"]
  y-axis "value" 0 --> 5
  bar [1, 3, 4, 3, 2, 1, 2, 2]
  line [1, 2, 4, 3, 2, 1, 2, 1]
```

The two passes are the same trick as in
[Product of Array Except Self](#/algo/problem/a08_product_of_array_except_self): compute
something from the left, something from the right, and combine them per index (see
[products from both sides](#/algo/learn/patterns/prefix-sums-and-products)).

## The solution

```solution
```

The second pass doesn't need a `right` array: the falling-run length only depends on the child
to the right, so one variable carries it, and the total is added up on the way.

**What to watch for.**

- **Strictly greater.** `>` in both passes. With `>=`, equal neighbors are forced apart and
  Example 2 returns 8 instead of 3.
- **Take the max, don't overwrite or add.** Overwriting with the right pass loses rising runs,
  and adding counts a child's 1 twice.
- **One pass isn't enough.** A left-to-right pass alone hands `[3, 2, 1]` one candy each.

## Complexity

- **Time: O(n).** Two passes.
- **Space: O(n)** for the left pass. The slope-counting version below needs O(1).

### O(1) space: count the slopes

The answer only depends on the lengths of the rising and falling runs, so it can be built in one
pass. Keep the length of the current climb (`up`), the current descent (`down`), and the climb
that led to the last peak (`peak`):

```python
def candy(self, ratings: list[int]) -> int:
    total = 1  # the first child
    up = down = peak = 0
    for i in range(1, len(ratings)):
        if ratings[i] > ratings[i - 1]:
            up += 1
            down = 0
            peak = up
            total += 1 + up  # one more than the child before
        elif ratings[i] == ratings[i - 1]:
            up = down = peak = 0
            total += 1  # equal: start over at 1
        else:
            up = 0
            down += 1
            # The new child gets 1, and everyone already on the descent gets one more, which
            # adds `down` in all. Once the descent is longer than the climb, the peak also needs
            # one more.
            total += down + (0 if peak >= down else 1)
    return total
```

Instead of fixing a descent's values later, it notices that adding a child at the bottom of a
descent is the same as giving every child on it one more, and pays for that at once.

## Pitfalls and variations

- **Equal ratings** are the classic bug: they need nothing, not equal candy.
- **The peak of two slopes** needs the longer slope's length, which only the max of both passes
  (or the `peak` check above) gets right.
- **A circle of children.** The first and last are now neighbors. Start the walk at a child with
  the lowest rating, who gets 1 in any best handout, and run the two passes on the row that
  starts and ends there.
- **Neighbors in a grid,** or any graph. The rule points from lower to higher rating along every
  edge, so the rules form a DAG, and each child needs 1 plus the most candy among its lower-rated
  neighbors: the longest chain of rising ratings ending at it. Process children in increasing
  order of rating: O(n log n) for the sort. The two passes are that idea for a line, where the
  longest chain into a child comes from the left or from the right.
- **Larger inputs.** The total is at most n(n + 1)/2, about 200 million for 20,000 children, which
  still fits in a 32-bit integer.

See the [greedy pattern](#/algo/learn/patterns/greedy) for more lower-bound-then-check
arguments, and [greedy or DP](#/algo/learn/dynamic-programming/greedy-or-dp) for when a one-way
recurrence like `left[i]` is all a problem needs.
