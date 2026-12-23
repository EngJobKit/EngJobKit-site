## Understand the problem

Three requirements: zeros go to the back, the non-zero numbers keep their **relative order**, and
the work happens **in place**, in `nums` itself. The order of the zeros doesn't matter, since they
are all the same.

- `[4, 0, 5, 0, 0, 3]` → `[4, 5, 3, 0, 0, 0]`.
- No zeros, like `[6, -2, 8]`: nothing changes.
- All zeros, or the zeros already at the back: nothing changes either.
- One element: nothing to move.

"Returns nothing" matters in Python: `nums = [x for x in nums if x] + ...` builds a new list and
points the local name at it, and the caller's list never changes. The tests read the caller's list.

## Brute force

**With a copy.** Collect the non-zeros, count the zeros, and write it all back:

```python
kept = [x for x in nums if x != 0]
nums[:] = kept + [0] * (len(nums) - len(kept))
```

That's O(n) time, but O(n) extra space for `kept`, which the problem rules out.

**In place, one zero at a time.** Remove each zero and append it at the end:

```python
for _ in range(nums.count(0)):
    nums.remove(0)  # searches from the front, then shifts everything after the zero
    nums.append(0)
```

Each `remove` is O(n): it searches for the first zero and then shifts every later element left by
one. With n/2 zeros that's **O(n²)**: hidden loops, as in
[Python operations that hide a loop](#/algo/learn/complexity/python-operations-that-hide-a-loop).
The large tests reject it.

> **Pitfall.** `nums.pop(i)` at each zero is also O(n²), but its shifting is a single memory move,
> fast enough that it can pass the tests in Python. The interviewer still wants O(n): don't count
> on the constant factor.

## The key insight: a read pointer and a write pointer

The copy version already says where everything goes: the k-th non-zero number ends up at index k.
So do the copy inside `nums`, with two indices moving left to right:

- `read` visits every element once;
- `write` is the next slot for a non-zero number. It moves only when one is written.

`write` never gets ahead of `read`, so writing at `write` only overwrites a slot that has already
been read: nothing is lost. This is the read-and-write shape of
[two pointers](#/algo/learn/patterns/two-pointers).

**Two passes.** Copy each non-zero to `nums[write]`, then fill `nums[write:]` with zeros. That's
correct, O(n) time and O(1) space.

**One pass.** Swap `nums[read]` and `nums[write]` instead of copying. The slots between `write` and
`read` hold exactly the zeros seen so far, so the swap sends a zero back to `read` and the zeros
end up at the back without a second pass. The invariant at every step:

```array
values: 4 5 0 0 0 3
pointers: write=2 read=5
highlight: 0 1
dim: 2 3 4
caption: non-zeros in order [0, write), zeros [write, read), unread [read, n)
```

Example 1, step by step:

```array
label: nums
values: 4 0 5 0 0 3
pointers: write=0 read=0
caption: 4 is not zero: swap it with itself, write moves to 1
---
label: nums
values: 4 0 5 0 0 3
pointers: write=1 read=1
highlight: 0
caption: a zero: read moves on, and write stays on the zero
---
label: nums
values: 4 0 5 0 0 3
pointers: write=1 read=2
highlight: 0
dim: 1
caption: 5 is not zero: swap nums[1] and nums[2]
---
label: nums
values: 4 5 0 0 0 3
pointers: write=2 read=5
highlight: 0 1
dim: 2 3 4
caption: two more zeros skipped. 3 swaps with the zero at write
---
label: nums
values: 4 5 3 0 0 0
pointers: write=3 read=6
highlight: 0 1 2
dim: 3 4 5
caption: done: the non-zeros in order, then the zeros
```

## The solution

```solution
```

**Why it works.** Each non-zero is swapped to `write`, and `write` counts the non-zeros seen, so
they arrive in their original order. Before the swap, `nums[write]` is either the same element
(`read == write`, no zero seen yet) or a zero, so the swap never moves a non-zero backwards past
another one.

## Complexity

- **Time: O(n).** One pass, at most one swap per element.
- **Space: O(1).** Two indices.

**The follow-up: fewest writes.** The two-pass version writes all n slots. The swap version writes
two slots for each non-zero that has a zero somewhere before it, and nothing else, if you skip the
self-swap with `if read != write`. When the zeros are few and near the end, that's almost no
writes. When the first element is a zero it's about 2n. If writes are expensive (flash memory, a
huge array), say which input you expect and pick the version that suits it.

## Pitfalls and variations

- **Rebinding instead of changing.** `nums = ...` in Python, or assigning a new array to the
  parameter in Java, leaves the caller's array as it was. Write into it, or use `nums[:] = ...`
  (which needs the extra list again).
- **Deleting by index inside a loop over the indices.** With
  `for i in range(len(nums))`, popping `nums[i]` and appending a zero slides the next element
  into index `i`, which the loop has just finished with. Two zeros in a row means the second is
  skipped: `[0, 0, 1]` becomes `[0, 1, 0]`.
- **Sorting.** `nums.sort(key=lambda x: x == 0)` is correct, because Python's sort is stable, but
  it's O(n log n) for an O(n) job. An unstable sort would scramble the non-zeros.
- **Swapping from both ends.** Two pointers from the outside in can move the zeros back, but they
  reorder the non-zeros.
- **Remove Element and Remove Duplicates from Sorted Array** are the same read-and-write walk: keep
  what passes a test, and return the count instead of filling the rest.
- **Zeros to the front.** Run the same walk from right to left.
- **Any predicate, stably.** Replace `!= 0` with any test: this is a stable partition in O(n) time
  and O(1) space, as long as the elements moved to the back are interchangeable. If they aren't,
  a stable in-place partition is much harder (O(n log n) by divide and conquer).
- **Three groups (Sort Colors: 0s, 1s, 2s).** Three pointers, the "Dutch national flag" partition,
  one pass. It's not stable, which doesn't matter for equal colors.
