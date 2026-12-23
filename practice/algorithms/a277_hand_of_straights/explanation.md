## Understand the problem

We must use every card, in groups of exactly `groupSize` cards whose numbers are consecutive.
Inside a group each number appears once, so duplicates always end up in different groups.

| `hand` | `groupSize` | Answer | Why |
|---|---|---|---|
| `[5, 3, 4, 10, 9, 11]` | 3 | True | 3, 4, 5 and 9, 10, 11 |
| `[1, 2, 2, 3, 4, 4]` | 3 | False | after 1, 2, 3 the cards 2, 4, 4 are left |
| `[4, 6, 5, 6, 5, 7]` | 2 | True | 4, 5 and 5, 6 and 6, 7 |
| `[1, 2, 3, 4]` | 3 | False | 4 cards can't make groups of 3 |
| `[7, 7, 3]` | 1 | True | every card is a group on its own |

Edge cases: a hand whose length isn't a multiple of `groupSize` fails at once; `groupSize = 1`
always works; numbers can be 0 or up to a billion, so don't index an array by card number.

## Brute force: try every way to group

Take any card. It belongs to one of the `groupSize` runs of consecutive numbers that contain it
(it could be the lowest card of its group, the second lowest, and so on). Try each run that the
hand can supply, take those cards out, and recurse on the rest. That is a
[backtracking](#/algo/learn/patterns/backtracking) search with up to `groupSize` branches per
group: exponential in the number of groups.

Most of those branches are hopeless, and one choice of card makes them all disappear.

## The key insight: the smallest card has no choice

Look at the **smallest** card, `x`. Its group can't contain anything below `x`, because there is
nothing below `x` in the hand. So `x` is the lowest card of its group, and the group is forced:

```
x, x + 1, ..., x + groupSize - 1
```

If any of those numbers is missing, no grouping exists. Otherwise take the group out; what's left
is a smaller hand with the same question, and its smallest card is again forced. There is never a
real choice, so the greedy can't go wrong. (Which copy of `x + 1` goes into the group doesn't
matter either: equal cards are interchangeable.)

Done on a sorted list, with a scan to find each card and remove it, that's O(n) per card, **O(n²)**
in all. The fix is to stop moving cards around and **count** them: a hash map from number to how
many copies are left makes taking a card out O(1). And when `x` has `c` copies left, all `c` of
them start groups, so the whole batch can be handled at once: each of `x` to `x + groupSize - 1`
needs at least `c` copies, and loses `c`.

Here is the count table for `hand = [5, 3, 4, 7, 5, 3, 6, 4, 5]` with `groupSize = 3`:

```grid
collabels: 3 4 5 6 7
rowlabels: left
2 2 3 1 1
highlight: 0,0
caption: the smallest number, 3, has 2 copies: 2 groups must start at 3
---
collabels: 3 4 5 6 7
rowlabels: left
0 0 1 1 1
highlight: 0,2
caption: take 3, 4, 5 twice; the smallest number left is 5, with 1 copy
---
collabels: 3 4 5 6 7
rowlabels: left
0 0 0 0 0
caption: take 5, 6, 7: every card is used, so True
```

And Example 2, `[1, 2, 2, 3, 4, 4]` with `groupSize = 3`, fails as soon as a forced group has a
hole:

```grid
collabels: 1 2 3 4
rowlabels: left
1 2 1 2
highlight: 0,0
caption: 1 has 1 copy: the group 1, 2, 3 is forced
---
collabels: 1 2 3 4
rowlabels: left
0 1 0 2
highlight: 0,1
caption: now 2 must start 2, 3, 4, but no 3 is left: False
```

```mermaid
flowchart TD
  A["count every number"] --> B["next number x, smallest first"]
  B --> C{"copies of x left?"}
  C -->|"0: used by lower groups"| B
  C -->|"c > 0"| D{"do x+1 .. x+groupSize-1<br/>each have c copies?"}
  D -->|no| E["return False"]:::bad
  D -->|yes| F["subtract c from each"]:::good
  F --> B
  B -->|"no numbers left"| G["return True"]:::good
```

### Why visiting numbers in sorted order is enough

When the loop reaches `x`, every smaller number has already been processed, and each one either
started its groups or was already at 0. So any copies of `x` still left are exactly the copies
that no lower group can take: they must be the lowest cards of their groups. That is the forced
move again, applied to many copies at once. If the loop finishes, every number reached 0 and
every card is in a group.

## The solution

```solution
```

`sorted(count)` sorts the **distinct** numbers, which is all we need. `Counter` returns 0 for a
number it has never seen, so a missing card is just a count that is too small.

**What to watch for.**

- **Copy the count before the inner loop.** The loop's first step sets `count[x]` to 0, so
  comparing the later cards against `count[x]` instead of the saved `starts` breaks it.
- **Skip numbers already at 0.** They were used up by groups that started lower down. Code that
  starts a group at every distinct number wrongly fails `[1, 2, 2, 3]` with `groupSize = 2`: after
  1, 2 and 2, 3, it tries to start a group at 3.
- **Use a map, not an array.** Card numbers go up to a billion.

## Complexity

- **Time: O(n log n)** for sorting the distinct numbers. Each run of the inner loop starts a
  batch of at least one group and steps over `groupSize` numbers, so all of them together take
  O(n).
- **Space: O(n)** for the counts.

## Pitfalls and variations

- **Starting groups from an arbitrary card.** A group started from the middle of a run can strand
  smaller cards. The smallest card is the one whose group is known.
- **Taking one group per number when it has several copies.** With `[1, 1, 2, 2, 3, 3]` and
  `groupSize = 3`, two groups start at 1; the batch subtract handles it, or loop once per copy.
- **A min-heap instead of sorting.** Push the distinct numbers into a heap and always look at the
  smallest one left; pop it once its count reaches 0. Same O(n log n), and it works when cards
  arrive over time.
- **O(n) without sorting.** A number `x` with no `x - 1` in the map starts a run of consecutive
  numbers, and no group can bridge the gap between two runs. So process each run on its own, from
  its start, left to right, exactly as above. Each number is visited a constant number of times.
- **Divide Array in Sets of K Consecutive Numbers** is the same problem under another name.
- **Split Array into Consecutive Subsequences** (groups of length 3 *or more*, input sorted) is
  harder: the groups' lengths aren't fixed, so the greedy appends each number to an existing
  sequence that ends just below it before starting a new one.

The [greedy pattern](#/algo/learn/patterns/greedy) covers when a forced or provably safe choice
lets you skip the search, and [hash maps](#/algo/learn/data-structures/hash-maps-and-sets) are
what make each step O(1).
