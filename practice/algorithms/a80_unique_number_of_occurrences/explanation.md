## Understand the problem

Two layers of counting. First, how many times does each distinct value occur? Second, does any
count appear twice among those counts?

| `arr` | Counts | Answer | Why |
|---|---|---|---|
| `[4, 4, 4, 9, 9, 2]` | 4: 3, 9: 2, 2: 1 | True | 3, 2 and 1 differ |
| `[5, 7, 7, 5]` | 5: 2, 7: 2 | False | 5 and 7 share the count 2 |
| `[1, 2, 3]` | 1: 1, 2: 1, 3: 1 | False | three values share the count 1 |
| `[8]` | 8: 1 | True | one value can't clash with anything |
| `[0, 0, 0]` | 0: 3 | True | still one distinct value |

Note what is compared: the counts of *different values*. The value 0 occurring three times is one
count, not three.

## Brute force

Count each distinct value by scanning the array, then compare every pair of counts:

```python
values = list(set(arr))
counts = [arr.count(v) for v in values]  # one scan of arr per value
for i in range(len(counts)):
    for j in range(i + 1, len(counts)):
        if counts[i] == counts[j]:
            return False
return True
```

With n elements and d distinct values, the counting costs O(n · d) and the comparing O(d²): up to
**O(n²)** when most values are distinct.

## The key insight: count once, then look for a repeated count

Both steps are standard [hashing](#/algo/learn/patterns/hashing) moves:

1. **"How many x?"** One pass with a dict from value to count gives every count at once, in O(n).
2. **"Is any count repeated?"** That's [Contains Duplicate](#/algo/problem/a07_contains_duplicate)
   on the dict's values: walk them with a set of the counts seen so far.

Example 2, `[5, 7, 7, 5]`:

```grid
collabels: 5 7
rowlabels: count
2 2
caption: step 1: one pass over arr counts each value
---
collabels: 5 7
rowlabels: count
2 2
highlight: 0,0
caption: step 2: 5's count, 2, is new; the set of counts is now {2}
---
collabels: 5 7
rowlabels: count
2 2
highlight: 0,1
caption: 7's count, 2, is already in the set: return False
```

The whole flow:

```mermaid
flowchart LR
  A["arr"] --> C["value to count<br/>(dict)"]
  C --> S{"count already<br/>in the set?"}
  S -- yes --> F["return False"]:::bad
  S -- no --> N["add it, next count"]
  N --> S
  N -- "no counts left" --> T["return True"]:::good
```

## The solution

```solution
```

Why it works: the dict holds exactly one entry per distinct value, with its count, so the second
loop sees each value's count once. It returns `False` at the first count that an earlier value
already had, and `True` only if all the counts were different.

The same check fits in one line, `len(set(counts.values())) == len(counts)`: the set drops
repeated counts, so it's smaller than the dict exactly when some count repeats. The loop has the
small advantage of stopping at the first repeat.

## Complexity

Write n for the length of `arr` and d for the number of distinct values.

- **Time: O(n).** One pass to count, then d ≤ n set operations, each O(1) on average.
- **Space: O(d)** for the dict and the set of counts.

| Approach | Time | Extra space |
|---|---|---|
| `arr.count` per value, compare every pair of counts | O(n · d + d²), up to O(n²) | O(d) |
| Sort `arr`, measure runs, sort the run lengths | O(n log n) | O(n) |
| Dict of counts, set of counts | O(n) | O(d) |

With at most 1,000 elements, even the O(n²) version runs in a few milliseconds, so the tests here
can only check that the answer is right. The
[input size](#/algo/learn/complexity/input-size-tells-you-the-target) doesn't force the faster
algorithm, but an interviewer still expects the O(n) one, and expects you to say why it's O(n).

## Pitfalls and variations

- **One count per element instead of per value.** Looping over `arr` and adding `counts[x]` to the
  set for every element adds 2 twice for `[2, 2]` and wrongly returns `False`. Loop over the
  dict's values.
- **Comparing the wrong things.** `len(set(arr)) == len(arr)` asks whether the *values* are
  distinct, a different question.
- **The counts fit in an array.** Every count is between 1 and n, so a list of n + 1 booleans can
  replace the set of counts. With values limited to -1000..1000, a list of 2,001 counts (index
  `x + 1000`) can replace the dict too.
- **Which values share a count?** Group values by count, a dict from count to a list of values,
  and report the groups with more than one value.
- **Fewest deletions to make every count unique** (for the letters of a string): sort the counts
  from largest to smallest and lower each one until it is below the previous kept count (or zero),
  adding up the deletions. That's a [greedy](#/algo/learn/patterns/greedy) follow-up.
- **Counts as indices** also drive bucket sort in
  [Top K Frequent Elements](#/algo/problem/a14_top_k_frequent_elements).
