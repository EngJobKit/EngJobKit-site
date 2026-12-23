## Understand the problem

This is [House Robber](#/algo/problem/a33_house_robber) with one change: the street is a ring, so
the last house is also next to the first. Choose houses with no two neighbours, counting that
extra pair, and maximise the money.

| `nums` | Answer | Houses robbed | Straight street would give |
|---|---|---|---|
| `[3, 6, 4]` | 6 | 1 | 7 (houses 0 and 2) |
| `[5, 1, 1, 5]` | 6 | 0 and 2 | 10 (houses 0 and 3) |
| `[6, 1, 2, 7, 5, 3, 4]` | 16 | 0, 3, 5 | 17 (houses 0, 2, 4, 6) |
| `[7]` | 7 | 0 | 7 |
| `[2, 9]` | 9 | 1 | 9 |

Edge cases: a single house has no neighbour and is simply robbed. With two or three houses every
house touches every other, so the answer is the richest one.

## Brute force: rob or skip, and remember house 0

On a straight street the recursion is: at house `i`, rob it (and jump to `i + 2`) or skip it
(and move to `i + 1`). The ring adds one rule: the last house is off limits if house 0 was
robbed. So the recursion must carry that fact along:

```python
def best(i: int, took_first: bool) -> int:
    if i >= n or (i == n - 1 and took_first):
        return 0  # past the end, or only the forbidden last house is left
    rob = nums[i] + best(i + 2, took_first or i == 0)
    skip = best(i + 1, took_first)
    return max(rob, skip)


answer = nums[0] if n == 1 else best(0, False)
```

Without a memo this makes about 1.6^n calls, as House Robber does. With a memo keyed by
`(i, took_first)` it is O(n): only `2n` different questions
([choosing the memo key](#/algo/learn/dynamic-programming/choosing-the-memo-key)). That's a
correct answer, but the flag threads through every call, and there is a neater way to see the
problem.

## The key insight: break the ring at one end

Houses 0 and `n - 1` can't both be robbed. So every valid plan falls in at least one of two
groups:

- it leaves out the **last** house, so it is a plan for the straight street `nums[0..n-2]`;
- it leaves out the **first** house, so it is a plan for the straight street `nums[1..n-1]`.

And going the other way, any plan for either straight street is valid on the ring, because it
can't contain both ends. So the answer is the better of the two straight-street answers, and the
ring has disappeared:

```mermaid
flowchart TD
  R["ring: nums[0..n-1]"] --> A["leave out house n-1<br/>street nums[0..n-2]"]
  R --> B["leave out house 0<br/>street nums[1..n-1]"]
  A --> M(["max of the two answers"]):::good
  B --> M
```

For `nums = [6, 1, 2, 7, 5, 3, 4]`:

```array
label: street A
values: 6 1 2 7 5 3 4
dim: 6
highlight: 0 3 5
caption: without house 6: best is 6 + 7 + 3 = 16
---
label: street B
values: 6 1 2 7 5 3 4
dim: 0
highlight: 1 3 6
caption: without house 0: best is 1 + 7 + 4 = 12
```

So the ring's answer is `max(16, 12) = 16`. Note
that the straight street over all seven houses gives 17 by robbing 0, 2, 4 and 6: exactly the plan
the ring forbids.

> **Key idea.** When a constraint ties the two ends of a sequence together, try splitting on it:
> "either this end is out, or that one is." Each case is the plain linear problem.

## Each street is plain House Robber

Walk a street left to right, keeping the best total over the houses seen so far and the best
total over all of them but the last
([one-dimensional DP](#/algo/learn/dynamic-programming/one-dimensional-dp)). At house `i`, skip
it (keep the first total) or rob it, which rules out house `i - 1` (the second total plus
`nums[i]`). For street A, `nums[0..5] = [6, 1, 2, 7, 5, 3]`:

```grid
collabels: 0 1 2 3 4 5
rowlabels: nums best
6 1 2 7 5 3
6 6 8 13 13 16
highlight: 1,3
caption: best[3] = max(best[2], best[1] + 7) = max(8, 13) = 13
---
collabels: 0 1 2 3 4 5
rowlabels: nums best
6 1 2 7 5 3
6 6 8 13 13 16
highlight: 1,5
caption: best[5] = max(best[4], best[3] + 3) = max(13, 16) = 16
```

And street B, `nums[1..6] = [1, 2, 7, 5, 3, 4]`:

```grid
collabels: 1 2 3 4 5 6
rowlabels: nums best
1 2 7 5 3 4
1 2 8 8 11 12
highlight: 1,5
caption: best ends at 12: rob houses 1, 3 and 6
```

Only the last two totals are ever read, so two variables replace each row.

## The solution

```solution
```

`rob_street(nums, lo, hi)` runs on index bounds instead of slices, so no copies are made. With
two houses, each street is a single house and the answer is the richer one. With one house both
streets would be empty, so that case returns `nums[0]` before anything else.

**Why it's correct.** Let `P` be the best plan on the ring. It can't hold both house 0 and house
`n - 1`, so it is a valid plan on street A or on street B, and that street's best is at least
`P`. Conversely, every plan on either street avoids one end, so it is valid on the ring and worth
at most `P`. So the larger street answer is exactly `P`.

## Complexity

- **Time: O(n).** Two passes over at most `n - 1` houses each.
- **Space: O(1).** Two running totals per pass. The memoized recursion with the `took_first`
  flag is also O(n) time, with O(n) space for the memo and the call stack.

## Pitfalls and variations

- **One house.** `nums[1:]` and `nums[:-1]` are both empty and give 0; the answer is `nums[0]`.
  Check `n == 1` first.
- **Solving the whole ring as a street.** It robs both ends whenever that pays, as in
  `[5, 1, 1, 5]` (10 instead of 6).
- **Dropping both ends at once.** `nums[1:-1]` is too strict: in `[9, 1, 2, 1, 1]` the best plan
  robs house 0 (9 + 2 = 11), which a street without either end can't find.
- **Slicing.** `nums[1:]` and `nums[:-1]` copy the list. That's still O(n) and fine in an
  interview; passing bounds avoids the copies.
- **Return the houses**: run the table version on the winning street and walk it back, as in
  House Robber.
- **Other rings.** The same split works for any "first and last are neighbours" DP: circular
  seating with no two adjacent, painting a ring of fences, or the
  [circular maximum subarray](#/algo/problem/a255_maximum_sum_circular_subarray), where the wrap
  is handled by a different trick.
- **Houses on a tree** (no robbing a node and its child): each node returns a pair, the best
  total with it robbed and without, combined in one depth-first pass.
