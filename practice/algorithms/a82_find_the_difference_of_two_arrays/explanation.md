## Understand the problem

We want two set differences: the values only in `nums1`, and the values only in `nums2`. Three
details matter:

- **Distinct values.** A value repeated in the input appears once in the answer.
- **The order of the two lists is fixed:** `nums1`'s leftovers first.
- **The order inside each list is free.** `[[1, 2], [5]]` and `[[2, 1], [5]]` are both right.

| `nums1` | `nums2` | Answer | Why |
|---|---|---|---|
| `[1, 2, 3, 4]` | `[3, 4, 5]` | `[[1, 2], [5]]` | 3 and 4 are shared |
| `[7, 7, 8, 9]` | `[8, 8, 9, 10, 10]` | `[[7], [10]]` | repeats are listed once |
| `[0, -1]` | `[-1, 0, 0]` | `[[], []]` | the same values on both sides |
| `[1, 2]` | `[3]` | `[[1, 2], [3]]` | nothing shared |

## Brute force: search the other array

For each value of `nums1`, scan `nums2` for it; if it's missing and not already in the answer, add
it. Then the same the other way round.

```python
only1 = []
for x in nums1:
    if x not in nums2 and x not in only1:  # both checks scan a list
        only1.append(x)
```

Each `in` on a list is a scan, so this is **O(n · m)** for arrays of lengths n and m, plus the
scans of the answer to skip repeats.

## The key insight: sets answer "is x in there?" in O(1)

A [hash set](#/algo/learn/data-structures/hash-maps-and-sets) does both jobs the brute force
does by scanning: it drops the repeats when it's built, and it answers membership in O(1) on
average. Build one set per array, then keep the values of each set that the other set lacks.

Example 1, with `set1 = {1, 2, 3, 4}` and `set2 = {3, 4, 5}`:

```array
label: set1
values: 1 2 3 4
pointers: x=0
highlight: 0
caption: 1 is not in set2: answer[0] = [1]
---
label: set1
values: 1 2 3 4
pointers: x=1
highlight: 0 1
caption: 2 is not in set2: answer[0] = [1, 2]
---
label: set1
values: 1 2 3 4
pointers: x=2
highlight: 0 1
dim: 2 3
caption: 3 and 4 are in set2: skip them
---
label: set2
values: 3 4 5
pointers: x=2
dim: 0 1
highlight: 2
caption: the other way round: only 5 is missing from set1, answer[1] = [5]
```

Walking each set, rather than each array, is what keeps the answer free of repeats: a set holds
each value once. This is the [hashing pattern](#/algo/learn/patterns/hashing) at its plainest:
replace a scan with a lookup.

## The solution

```solution
```

Why it works: `set1 - set2` holds exactly the values that occur in `nums1` (they're in `set1`)
and nowhere in `nums2` (they're not in `set2`), each once, because a set has no repeats. The same
holds for `set2 - set1`.

The sets come out in no particular order. That's allowed here, which is why the tests accept the
values of each list in any order.

## Complexity

- **Time: O(n + m).** Building the sets is one pass over each array, and each difference checks
  every element of one set against the other, O(1) per check on average.
- **Space: O(n + m)** for the two sets (and the answer, which is at most that big).

| Approach | Time | Extra space |
|---|---|---|
| Scan the other array for each value | O(n · m) | O(1) besides the answer |
| Sort both, walk them together | O((n + m) log(n + m)) | O(1) if sorting in place |
| Two sets | O(n + m) | O(n + m) |

With at most 1,000 values per array, even the O(n · m) scan finishes in milliseconds, so the tests
here can only check that the answer is right. The
[input size](#/algo/learn/complexity/input-size-tells-you-the-target) doesn't force sets, but an
interviewer still expects them, and expects you to say what the scan would cost on large inputs.

## Pitfalls and variations

- **Repeats in the answer.** `[x for x in nums1 if x not in set2]` lists 7 twice for Example 2.
  Loop over `set1`, not `nums1`.
- **Swapping the lists.** `answer[0]` belongs to `nums1`. The order inside each list is free; the
  order of the two lists is not.
- **`x not in nums2` on the list.** It looks just like the set version and is O(m) per check.
- **Sorted inputs, or little memory.** Sort both arrays and walk them with
  [two pointers](#/algo/learn/patterns/two-pointers), as in a merge: when the smaller current value
  is missing from the other array, it belongs to its side's answer. Skip runs of equal values as
  you go. O(1) extra space if you may sort the inputs in place.
- **Symmetric difference** (all values in exactly one array, as one list): `set1 ^ set2`.
- **Intersection** (values in both): `set1 & set2`. If repeats count (`[1, 1, 2]` and `[1, 1, 1]`
  share two 1s), use counts instead: `Counter(nums1) & Counter(nums2)` keeps the smaller count of
  each value, and `Counter(nums1) - Counter(nums2)` is the difference with repeats.
- **Arrays too big for memory:** split both arrays into files by hash of the value (equal values
  land in the same file), then compare each pair of files with sets, or sort both externally and
  merge.
