## Understand the problem

Lexicographic order is dictionary order, and for single digits it is plain numeric order: read
`[1, 3, 2]` as the number 132. The next permutation is then the next larger number you can make
from the same digits:

| `nums` | Next | As numbers |
|---|---|---|
| `[1, 2, 3]` | `[1, 3, 2]` | 123 → 132 |
| `[1, 3, 2]` | `[2, 1, 3]` | 132 → 213 |
| `[2, 3, 1]` | `[3, 1, 2]` | 231 → 312 |
| `[3, 2, 1]` | `[1, 2, 3]` | the largest: wrap round to the smallest |
| `[1, 1, 5]` | `[1, 5, 1]` | equal values are interchangeable |

[Work a few by hand](#/algo/learn/approach/clarify-and-work-examples) and a pattern shows: the
change happens as far to the right as possible, exactly like counting. Edge cases: one value
(the answer is itself), all values equal (also itself, since it is both the largest and the
smallest arrangement), and the largest arrangement, which wraps.

## Brute force: list every permutation

Generate all the permutations ([backtracking](#/algo/learn/patterns/backtracking) or
`itertools.permutations`), sort them, find `nums` and take the one after it, wrapping at the
end. Or, slightly better, walk the permutations of the sorted values in order and stop at the
first one larger than `nums`.

There are up to n! permutations: 3.6 million for n = 10, and for n = 100 a number with 158
digits. **O(n! · n) time**, hopeless beyond about 10 values. The time-limited tests use 100
values with the answer far along the order, and the problem also asks for O(1) extra space,
which rules out storing the permutations.

## The key insight: change the rightmost position that can still grow

Counting from 1299 to 1300: the trailing 9s can't grow, so the digit before them goes up by one
and everything after it resets to its smallest. Permutations work the same way, except the
"digits" are fixed and can only be rearranged.

**Which suffix can't grow?** A suffix that never increases, read left to right, such as
`7, 6, 5, 3, 1`, is already the largest arrangement of its values. Take the longest such suffix.

**The pivot.** The value just before that suffix, `nums[i]` with `nums[i] < nums[i + 1]`, is the
rightmost position that can grow. If there is no such `i`, the whole list is non-increasing: it
is the largest permutation, and the answer is the smallest one.

**Grow it as little as possible.** Swap the pivot with the smallest suffix value that is larger
than it. The suffix is in decreasing order, so that value is the **rightmost** one larger than
the pivot: scan from the right.

**Reset the suffix to its smallest.** After the swap the suffix is still in decreasing order (the
value swapped in fits where the old one was). Its smallest arrangement is increasing order, so
reverse it with [two pointers](#/algo/learn/patterns/two-pointers). No sort is needed.

On `[1, 5, 8, 4, 7, 6, 5, 3, 1]`:

```array
values: 1 5 8 4 7 6 5 3 1
highlight: 4..8
caption: 7 6 5 3 1 never increases: already its largest order
---
values: 1 5 8 4 7 6 5 3 1
pointers: i=3
highlight: 3
caption: pivot: nums[3] = 4 is smaller than the 7 after it
---
values: 1 5 8 4 7 6 5 3 1
pointers: i=3 j=6
highlight: 3 6
caption: scanning from the right, the first value larger than 4 is the 5
---
values: 1 5 8 5 7 6 4 3 1
pointers: i=3 j=6
highlight: 3 6
caption: swap: position 3 grows from 4 to 5, the smallest step up
---
values: 1 5 8 5 1 3 4 6 7
highlight: 4..8
caption: reverse the suffix into increasing order: the next permutation
```

## The solution

```solution
```

Why it is correct: every position left of the pivot must stay as it is, since changing any of
them by the smallest amount would be a bigger jump than changing the pivot (and no arrangement of
the suffix alone is larger). The pivot must grow, and the smallest larger value available to it
is the one chosen. With the first `i + 1` positions fixed as small as possible, the rest must be
the smallest arrangement of the remaining values, which is increasing order. When there is no
pivot, the list is the last permutation, and reversing it gives the first.

Duplicates need the two comparisons exactly as written:

- **`nums[i] >= nums[i + 1]`** in the pivot scan, so equal neighbours join the suffix. With `>`,
  `[1, 5, 5]` would pick the first 5 as the pivot, and no suffix value is larger than it.
- **`nums[j] <= nums[i]`** in the partner scan, which stops at the *rightmost* larger value. In
  `[4, 5, 5, 3]`, swapping the 4 with the second 5 leaves the suffix `5, 4, 3`, still decreasing.
  Swapping with the first 5 gives `4, 5, 3`, and reversing that is not increasing order.

## Complexity

- **Time: O(n).** Each of the three steps scans at most the whole list once.
- **Space: O(1) extra.** Two indices and swaps in place.

## Pitfalls and variations

- **Forgetting the wrap-round.** With no pivot, `i` ends at -1. Reversing from `i + 1 = 0`
  handles it without a special case.
- **Sorting the suffix** instead of reversing it is correct but O(n log n), and misses why the
  reverse works.
- **Swapping with the smallest larger value found from the left** picks the wrong copy when it
  repeats (see above).
- **Previous permutation**: the mirror image. Find the rightmost `i` with
  `nums[i] > nums[i + 1]`, swap with the rightmost smaller value, reverse the suffix.
- **The k-th permutation** of `1..n` doesn't need k steps: each position's value follows from
  dividing k by factorials, (n - 1)! permutations per choice of first value.
- **All distinct permutations in order**: start from the sorted list and call this n! - 1 times.
  It handles duplicates without a set, unlike plain backtracking.
- **Next greater number with the same digits** is this algorithm on the digits of an integer.
- In C++, `std::next_permutation` does exactly this and returns `false` when it wraps. Mention
  it, but expect to write it by hand.
