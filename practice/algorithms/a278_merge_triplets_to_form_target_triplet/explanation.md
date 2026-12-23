## Understand the problem

A merge overwrites one triplet with the position-by-position maximum of two. Repeating it, any
triplet we build is the maximum of some group of the original triplets: merge them one at a time
into the same slot. The question is whether some group has the target as its maximum.

| `triplets` | `target` | Answer | Why |
|---|---|---|---|
| `[[1,4,2], [3,1,2], [2,2,6], [3,2,1]]` | `[3,4,2]` | True | merge `[1,4,2]` and `[3,1,2]` |
| `[[2,5,1], [4,1,3]]` | `[4,5,2]` | False | the only 4 comes with a 3, above the target's 2 |
| `[[6,1,1], [1,6,1], [1,1,6], [7,6,6]]` | `[6,6,6]` | True | the first three together |
| `[[1,2,3]]` | `[1,2,3]` | True | zero merges is allowed |
| `[[1,1,1], [2,2,2]]` | `[3,3,3]` | False | nothing reaches 3 |

Things to notice: merges can't lower a value, the target may need three different triplets (one
per position), and a triplet can match the target in one position while being useless because
of another.

## Brute force: build every reachable triplet

Every reachable triplet is the maximum of a non-empty group of the originals, so we could build
them all: keep a set, and for each new triplet add its merge with everything already in the set.

```python
def mergeTriplets(self, triplets: list[list[int]], target: list[int]) -> bool:
    reachable = set()
    for t in triplets:
        t = tuple(t)
        reachable |= {tuple(max(p, q) for p, q in zip(r, t)) for r in reachable}
        reachable.add(t)
    return tuple(target) in reachable
```

There are up to 2^n groups. Many share a maximum, but with values up to 1000 the set can still
hold millions of triplets after a few thousand inputs. Far too slow, and most of the work builds
triplets that have already overshot the target.

## The key insight: throw out what overshoots, then merge everything else

**Values only go up.** A merge takes maximums, so once a position holds a value above the
target's, every later merge keeps it above. So a triplet with **any** value above the target's
can never be part of a group that ends at the target. Call the others **safe**: each of their
values is at most the target's in the same position.

**Merging a safe triplet never hurts.** It can't push a position above the target, and it can
only raise positions toward it. So among all groups of safe triplets, the group of **all** of
them has the largest maximum, position by position, and it's still at most the target. If that
maximum isn't the target, no group's is.

That is the exchange argument in its simplest form. Take any group that produces the target.
It contains only safe triplets (an unsafe one would overshoot), so adding the remaining safe
triplets to it keeps the result at most the target, and at least what the group already had,
which was the target. The greedy "merge every safe triplet" is never worse than any plan.

In Example 1, `[2, 2, 6]` is unsafe (6 > 2), and the three safe triplets merge to the target:

```grid
collabels: a b c
rowlabels: "[1,4,2]" "[3,1,2]" "[2,2,6]" "[3,2,1]" merged
1 4 2
3 1 2
2 2 6
3 2 1
3 4 2
dim: 2,0 2,1 2,2
highlight: 4,0 4,1 4,2
caption: skip [2,2,6]; the max of the rest, position by position, is [3,4,2]
```

Example 2 fails because the only triplet that could supply the 4 is unsafe:

```grid
collabels: a b c
rowlabels: "[2,5,1]" "[4,1,3]" merged target
2 5 1
4 1 3
2 5 1
4 5 2
dim: 1,0 1,1 1,2
highlight: 2,0 2,2
caption: [4,1,3] has 3 > 2, so the merge stops at [2,5,1]: a and c fall short
```

The pass is a [running state](#/algo/learn/patterns/running-state-in-one-pass): the merge of the
safe triplets seen so far, three numbers, updated once per triplet.

```mermaid
flowchart TD
  A["next triplet a, b, c"] --> B{"any value above the target's?"}
  B -->|yes| C["skip it: it would overshoot for good"]:::bad
  B -->|no| D["merge it in:<br/>take the max in each position"]:::good
  C --> A
  D --> A
  A -->|no triplets left| E["return merged == target"]
```

## The solution

```solution
```

**Why it works.** Unsafe triplets can't be in any group that reaches the target, and the merge
of all safe triplets is the largest triplet reachable without overshooting. So the target is
reachable exactly when that merge equals it.

An equivalent way to write it: keep three flags, and for each safe triplet set the flag of every
position where it equals the target. The answer is whether all three flags are set. It's the
same test, since a safe triplet's merge reaches the target in a position exactly when some safe
triplet has the target's value there.

## Complexity

- **Time: O(n).** Constant work per triplet.
- **Space: O(1).** Three running maximums.

## Pitfalls and variations

- **Checking each position separately, without the safety test.** In
  `[[3, 5, 1], [1, 4, 2]]` with target `[3, 4, 2]`, every target value appears somewhere, but
  the only 3 comes with a 5, so the answer is False.
- **Only trying pairs.** Example 3 needs three triplets, one for each position.
- **Simulating merges.** It works, but the number of reachable triplets explodes, and the real
  question never needed the merges themselves.
- **More positions.** With `k` values per tuple, the same filter and running maximum take
  O(n × k).
- **Bitwise OR instead of max.** "Can some subset of `nums` OR together to exactly `target`?" is
  the same problem, one bit per position: keep the numbers with no bit outside `target`
  (`x | target == target`), OR them all, and compare. See
  [bit manipulation](#/algo/learn/data-structures/bit-manipulation).
- **Which triplets to merge?** Return the indices of the safe triplets that hold a target value,
  one per position: at most three triplets, so at most two merges.

The [greedy pattern](#/algo/learn/patterns/greedy) explains the exchange argument used above.
