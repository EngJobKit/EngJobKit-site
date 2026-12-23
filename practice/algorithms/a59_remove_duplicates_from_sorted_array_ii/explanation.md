## Understand the problem

Each value may stay at most twice. Extra copies go, the order is kept, and the result fills the
first `k` slots of the same array.

| `nums` | `k` | First `k` elements afterwards |
|---|---|---|
| `[2, 2, 2, 3]` | 3 | `[2, 2, 3]` |
| `[0, 0, 1, 1, 1, 1, 5, 6, 6, 6]` | 7 | `[0, 0, 1, 1, 5, 6, 6]` |
| `[-1, 0, 0, 3]` | 4 | unchanged |
| `[7, 7, 7, 7, 7]` | 2 | `[7, 7]` |
| `[5]` | 1 | `[5]` |

Questions worth asking: is the input always sorted (yes, so copies of a value are adjacent), and
does the order of the kept elements matter (yes, it must stay sorted)? It also helps to ask
yourself how the answer changes for "at most k copies", because the clean solution handles any k.

## Brute force

**Delete the extra copies.** Walk the array counting the length of the current run, and delete an
element when its run is already two long:

```python
i, run = 1, 1
while i < len(nums):
    if nums[i] == nums[i - 1]:
        run += 1
    else:
        run = 1
    if run > 2:
        del nums[i]  # shifts everything after i one slot left
    else:
        i += 1
return len(nums)
```

It's correct, but every deletion shifts the rest of the array, so it's **O(n²)** in the worst case
(a long run of one value). Building a new list instead is O(n) time but **O(n) extra space**, which
the problem rules out.

## The key insight: compare with the answer, two slots back

Use [read and write pointers](#/algo/learn/patterns/same-direction-and-one-per-sequence), as in
[Remove Duplicates from Sorted Array](#/algo/problem/a58_remove_duplicates_from_sorted_array):
`nums[0..write-1]` is the answer built so far, and each element read is either appended to it or
skipped.

When should `x` be skipped? When the answer already ends with two copies of `x`. The answer is
sorted, so if `nums[write - 2] == x`, everything from `nums[write - 2]` to the end of the answer
lies between `x` and `x`, and so equals `x`: two copies are already there. If
`nums[write - 2] != x`, it's smaller than `x`, and the answer holds at most one copy. One
comparison decides it, with no counter.

`nums = [0, 0, 1, 1, 1, 1, 5, 6, 6, 6]`, partway through:

```array
label: nums
values: 0 0 1 1 1 1 5 6 6 6
pointers: write=2 read=2
highlight: 0 1
caption: x = 1, nums[write - 2] = 0: differs, so keep. Writes onto itself
---
label: nums
values: 0 0 1 1 1 1 5 6 6 6
pointers: write=4 read=4
highlight: 0..3
caption: the second 1 was kept too. x = 1, nums[write - 2] = 1: two copies, skip
---
label: nums
values: 0 0 1 1 1 1 5 6 6 6
pointers: write=4 read=6
highlight: 0..3
caption: the fourth 1 is skipped too. x = 5, nums[write - 2] = 1: keep
---
label: nums
values: 0 0 1 1 5 1 5 6 6 6
pointers: write=5 read=7
highlight: 0..4
caption: 5 copied to nums[4]. x = 6, nums[write - 2] = 1: keep
---
label: nums
values: 0 0 1 1 5 6 6 6 6 6
pointers: write=7 read=9
highlight: 0..6
caption: two 6s kept. x = 6, nums[write - 2] = 6: skip. k = 7
```

### Why not compare with the input?

Comparing `nums[read]` with `nums[read - 2]` looks equivalent, and it would be on an untouched
array. But the writes change the array behind `read`. Take `[1, 1, 1, 2, 2, 3]`:

```array
label: nums
values: 1 1 1 2 2 3
pointers: write=2 read=3
highlight: 0 1
caption: the third 1 was skipped. x = 2 is kept: it goes to nums[2]
---
label: nums
values: 1 1 2 2 2 3
pointers: write=3 read=4
highlight: 0..2
caption: x = 2, but nums[read - 2] = nums[2] now holds 2: wrongly skipped
```

The second 2 is lost, because `nums[2]` no longer holds the input's 1. `nums[write - 2]` is
always part of the answer, so it's always right.

## The solution

```solution
```

**Why it's correct.** The loop keeps one fact true: `nums[0..write-1]` is the correct answer for
the elements read so far. Appending `x` when the answer's last two elements aren't both `x` keeps
it true, and the argument above shows that `nums[write - 2] == x` is exactly that test. The first
two elements are always kept (`write < 2`), since no value can have two copies before them.
`write` never exceeds the read position, so no element is overwritten before it's read.

## Complexity

- **Time: O(n).** One pass, one comparison and at most one copy per element.
- **Space: O(1).** One index besides the loop.

These tests can't separate this from deleting with `del nums[i]`: the O(n²) shifting runs in C
and finishes in milliseconds at these sizes, so the tests check only that the answer is right. The
interviewer still expects the O(n) pass.

## Pitfalls and variations

- **Comparing with `nums[read - 2]`** or `nums[read - 1]`: those slots may have been overwritten.
  `[1, 1, 1, 2, 2, 3]` catches it.
- **A run counter that isn't reset.** Counting the current run works, but the count must restart
  at 1 whenever the value changes, and the "keep" test must use the count after updating it.
- **Forgetting the first two elements.** With `write < 2` they're always kept; without it,
  `nums[write - 2]` reads from the end of the array in Python.
- **At most `m` copies:** replace 2 with `m` everywhere: keep `x` if `write < m` or
  `x != nums[write - m]`. With `m = 1` this is
  [Remove Duplicates from Sorted Array](#/algo/problem/a58_remove_duplicates_from_sorted_array).
- **Unsorted input:** adjacency no longer groups copies, so count with a hash map (O(n) space)
  and keep an element while its count is at most 2.
- **The same "compare with the output, not the input" idea** shows up whenever an array is
  rewritten in place while it's read, for example in
  [Remove Element](#/algo/problem/a57_remove_element) and when compressing runs of characters.
