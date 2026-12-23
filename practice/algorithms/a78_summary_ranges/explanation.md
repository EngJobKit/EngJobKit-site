## Understand the problem

Split the numbers into **runs** of consecutive integers and write each run as one string. The
shortest list of ranges is the one where every run is as long as it can be: if two ranges could
be joined (the second starts right after the first ends), the list wasn't the shortest.

| `nums` | Output | Why |
|---|---|---|
| `[1, 2, 3, 7, 9, 10]` | `["1->3", "7", "9->10"]` | three runs |
| `[]` | `[]` | nothing to summarize |
| `[5]` | `["5"]` | a run of one number has no arrow |
| `[3, 5]` | `["3", "5"]` | 4 is missing, so two runs |
| `[-1, 0, 1]` | `["-1->1"]` | runs can cross zero |
| `[-2147483647, 2147483647]` | `["-2147483647", "2147483647"]` | the extremes are far apart |

Two facts about the input do most of the work: it's sorted, and it has no repeats.

## Brute force: ask about each number's neighbours

An idea borrowed from [Longest Consecutive Sequence](#/algo/problem/a11_longest_consecutive_sequence):
a number starts a range if `x - 1` is not in the array, and ends one if `x + 1` is not.

```python
ranges = []
for x in nums:
    if x - 1 not in nums:  # x starts a range
        start = x
    if x + 1 not in nums:  # x ends it
        ranges.append(str(start) if start == x else f"{start}->{x}")
return ranges
```

It's correct, but `in` on a list scans it from the front, so each check costs O(n): **O(n²)** in
all. For 10^5 numbers that's around 10^10 comparisons. Turning `nums` into a set first makes it
O(n), at the cost of O(n) extra memory, and it still ignores the sorted order, which already
answers both questions.

## The key insight: a run is a contiguous stretch

In a sorted array of distinct integers, if `x + 1` is present at all, it's the very next element:
anything between `x` and `x + 1` would have to be a number strictly between them, and there is
none. So a run is a stretch of the array where each element is exactly one more than the element
before it, and a range ends exactly where that fails.

That turns the problem into one left-to-right walk with
[two pointers](#/algo/learn/patterns/two-pointers): `start` marks the first element of the current
run, and `i` moves forward while the run continues.

```array
label: nums
values: 1 2 3 7 9 10
pointers: start=0 i=2
highlight: 0..2
caption: 2 = 1 + 1 and 3 = 2 + 1, but 7 != 3 + 1: write "1->3"
---
label: nums
values: 1 2 3 7 9 10
pointers: start=3 i=3
dim: 0..2
highlight: 3
caption: 9 != 7 + 1, so the run is just 7: write "7"
---
label: nums
values: 1 2 3 7 9 10
pointers: start=4 i=5
dim: 0..3
highlight: 4 5
caption: 10 = 9 + 1, then the array ends: write "9->10"
```

The result grows to `["1->3", "7", "9->10"]`. Every element is looked at once.

This is the same "extend or start a new one" step as
[merging intervals](#/algo/learn/patterns/intervals): think of each number `x` as the interval
`[x, x]`, already sorted, and merge the ones that touch.

## The solution

```solution
```

Why it works: each run stops only where the next number isn't one more (or where the array ends),
so every run is as long as possible, and the next run starts right after it. The runs cover every
element once, in order, so the ranges come out sorted, and no two of them could be joined: between
them is a gap of at least one missing integer.

Another common way to write it is a `for` loop that closes the current range when it sees a gap:

```python
ranges = []
start = 0
for i in range(1, len(nums) + 1):
    # Close the range [start, i - 1] at a gap or at the end of the array.
    if i == len(nums) or nums[i] != nums[i - 1] + 1:
        a, b = nums[start], nums[i - 1]
        ranges.append(str(a) if a == b else f"{a}->{b}")
        start = i
return ranges
```

Letting `i` run one past the end is what writes out the last range. Stopping at `len(nums) - 1`
and forgetting to write it after the loop is the most common bug here.

## Complexity

- **Time: O(n).** The inner loop only moves `i` forward, and the outer loop picks up where it
  stopped, so `i` passes each element once. Building each string costs O(number of digits), at
  most 11 characters per number.
- **Space: O(1)** besides the output list, which can hold up to n strings (when no two numbers
  are consecutive).

| Approach | Time | Extra space |
|---|---|---|
| `x - 1 in nums` and `x + 1 in nums` on the list | O(n²) | O(1) |
| The same with a set | O(n) | O(n) |
| One walk with two pointers | O(n) | O(1) |

## Pitfalls and variations

- **Dropping the last range**, in the `for`-loop style above. Test with an array whose last run
  is longer than one number, and with `[5]`.
- **Integer overflow in Java and C++.** `nums[i + 1] - nums[i] == 1` on
  `[-2147483647, 2147483647]` overflows (in C++ that's undefined behaviour).
  `nums[i] + 1 == nums[i + 1]` is safe only behind the `i + 1 < n` check: then `nums[i]` is
  smaller than another int, so it isn't the largest one. A 64-bit `long` removes the question.
- **Formatting.** A single number has no arrow, and negative numbers keep their sign:
  `"-3->-2"`, not `"-3-2"`.
- **Duplicates allowed** (`[1, 1, 2]`): a repeat neither breaks the run nor extends it, so extend
  while the next number is equal *or* one more.
- **Missing ranges** (given `lower` and `upper`, list the gaps instead): walk the same way and
  write out `[previous + 1, current - 1]` whenever that's not empty, including before the first
  number and after the last.
- **Unsorted input:** sort first (O(n log n)), or use the set approach (O(n) time and space).
- **Numbers arriving one at a time** (keep the summary up to date after each insert): keep the
  ranges in a sorted structure and merge a new number with its neighbours, as in
  [Insert Interval](#/algo/problem/a15_insert_interval).
