## Understand the problem

Put all `m + n` values in one sorted list and the median is its middle: one value when the count
is odd, the average of two when it is even. Here is the example this page uses throughout, with
`m = 4` and `n = 6`:

```array
label: merged
values: 3 4 10 11 15 16 17 20 24 29
highlight: 0..4
caption: lower half 3..15, upper half 16..29: median (15 + 16) / 2 = 15.5
```

The median only cares about **where the list splits** into a lower half and an upper half. Let
the lower half hold `half = (m + n + 1) // 2` values, so it gets the extra one when the count is
odd. Then:

- **odd count**: the median is the largest value of the lower half;
- **even count**: it is the average of the largest value of the lower half and the smallest value
  of the upper half.

Cases to say out loud:

- **One array empty** (Example 3): the median of the other one.
- **One array entirely below the other**: `[1, 2, 3]` and `[4, 5, 6]` → 3.5. The split falls at an
  array's end.
- **Very different sizes**: `[5]` and `[1, 2, 3, 4, 6, 7, 8]` → 4.5.
- **Duplicates across the arrays**: `[1, 1, 1]` and `[1, 1]` → 1.0.
- **The two middle values in different arrays**: 15 and 16 above.

## Brute force: merge

Put all the values together and read the middle. `sorted` does it in one line; a
[two-pointer](#/algo/learn/patterns/two-pointers) merge does it in linear time:

```python
merged = sorted(nums1 + nums2)  # or a two-pointer merge, O(m + n)
t = len(merged)
if t % 2 == 1:
    return float(merged[t // 2])
return (merged[t // 2 - 1] + merged[t // 2]) / 2
```

A merge is **O(m + n)** time and space. Walking the two pointers only as far as the middle,
without storing anything, gets the space down to O(1), but the time is still O(m + n).

With at most 2,000 values, merging takes microseconds, so the tests can't time the difference. The
problem asks for O(log(m + n)), and that is the whole question: an interviewer who asks it is
waiting for the binary search.

## The key insight: search for the split, not a value

The lower half is made of a **prefix of each array**: some first `i` values of `nums1` and some
first `j` values of `nums2`. (Each array is sorted, so if the lower half holds a value of
`nums1`, it can hold everything before it too.) Since the lower half has `half` values,
`j = half - i`. **The whole split is one number, `i`.**

Call the shorter array `A` and the other `B`. In the example, `A = [11, 16, 17, 24]`,
`B = [3, 4, 10, 15, 20, 29]` and `half = 5`. With `i = 1` and `j = 4`:

```array
label: A
values: 11 16 17 24
pointers: i=1
highlight: 0
---
label: B
values: 3 4 10 15 20 29
pointers: j=4
highlight: 0..3
caption: lower half: 11 from A and 3 4 10 15 from B. Five values, as needed
```

A split is right when nothing in the lower half is bigger than anything in the upper half.
Within each array that's automatic, because the array is sorted. Across the arrays it takes two
comparisons:

- `A[i - 1] <= B[j]`: A's largest lower value isn't above B's smallest upper value, and
- `B[j - 1] <= A[i]`: B's largest lower value isn't above A's smallest upper value.

A missing value (index -1, or one past the end) counts as minus or plus infinity, so it never
breaks a comparison. Here `11 <= 20` and `15 <= 16`: the split is right, and the median is
`(max(11, 15) + min(16, 20)) / 2 = 15.5`.

**When a split is wrong, you know which way to move.** If `B[j - 1] > A[i]`, B gave too many
values to the lower half and A too few: `i` must grow. Growing `i` makes `A[i]` larger and
`B[j - 1]` smaller, so once this test fails it keeps failing. Over all `i`, "too few from A?"
reads yes, ..., yes, no, ..., no:

```grid
rowlabels: i j "too few?" "too many?"
0 1 2 3 4
5 4 3 2 1
yes no no no no
no no yes yes yes
highlight: 0,1 1,1 2,1 3,1
caption: too few: B[j-1] > A[i]; too many: A[i-1] > B[j]. Only i = 1 passes
```

So [binary search](#/algo/learn/patterns/binary-search) for the **first `i` that isn't too few**.
That `i` is never too many either: `i - 1` was too few, which says `B[j] > A[i - 1]`, exactly the
first comparison. (If `i = 0`, there is no `A[i - 1]` to be too big.) One boundary search, the
same template as [Koko Eating Bananas](#/algo/problem/a45_koko_eating_bananas).

The search on the example, over `i` in `0..4`:

```array
label: A
values: 11 16 17 24
pointers: i=2
highlight: 0..1
---
label: B
values: 3 4 10 15 20 29
pointers: j=3
highlight: 0..2
caption: i = 2: B[2] = 10 <= A[2] = 17, not too few. Answer <= 2: hi = 2
---
label: A
values: 11 16 17 24
pointers: i=1
highlight: 0
---
label: B
values: 3 4 10 15 20 29
pointers: j=4
highlight: 0..3
caption: i = 1: B[3] = 15 <= A[1] = 16, not too few. hi = 1
---
label: A
values: 11 16 17 24
pointers: i=0
---
label: B
values: 3 4 10 15 20 29
pointers: j=5
highlight: 0..4
caption: i = 0: B[4] = 20 > A[0] = 11, too few from A. lo = 1
```

Now `lo == hi == 1`, the split drawn earlier: the median is 15.5.

**Why the shorter array.** With `A` the shorter one, every `i` in `0..m` gives a `j = half - i`
between 0 and `n`. Search the longer one and `j` can leave the array: for `[1, 2, 3, 4, 5, 6]` and
`[7]`, `half = 4`, and taking all six values of the first array leaves `j = -2`. It also makes the
search O(log min(m, n)).

## The solution

```solution
```

**Why it's correct.** The search finds the first `i` that isn't too few; it exists, because
`i = m` never is (`A[m]` is plus infinity). As shown above, that `i` isn't too many either, so the
split puts the `half` smallest values on the left. The lower half's largest value and the upper
half's smallest value are then the two candidates for the middle, and the parity of `m + n`
picks between them.

**Inside the loop no sentinels are needed.** `i` stays below `m` (it's below `hi`), so `A[i]`
exists, and `j = half - i` is at least 1 (because `half >= m`), so `B[j - 1]` exists. Only the
final four values can fall off an end, which is where the infinities come in. With an even total
both halves are non-empty, so the average never involves an infinity.

**The version you'll see most often** checks both conditions at each step: if `A[i - 1] > B[j]`,
set `hi = i - 1`; else if `B[j - 1] > A[i]`, set `lo = i + 1`; else the split is right and it
returns the median from inside a `while lo <= hi` loop. It is the same idea, with sentinels in
every step. Either is a good answer.

## Another way: discard half of the k-th smallest

The median is the k-th smallest value (or the average of two) with `k` about `(m + n) / 2`. To
find the k-th smallest of two sorted arrays, compare `A[k // 2 - 1]` with `B[k // 2 - 1]`. The
smaller one and everything before it can't be the k-th (at most `k - 2` values are below it), so
drop those `k // 2` values and look for the `(k - k // 2)`-th smallest of what's left. Each round
halves `k`: O(log(m + n)). It generalizes nicely, but it has more boundaries to get right (an array
shorter than `k // 2`) than the split search.

## Complexity

- **Time: O(log min(m, n)).** The search runs over `0..m` for the shorter array: at most 10 steps
  for 1,000 values, each O(1). That is within the O(log(m + n)) the problem asks for.
- **Space: O(1).** A few indices and four boundary values.

## Pitfalls and variations

- **Not swapping to the shorter array.** `j` goes out of range, or needs extra clamping.
- **Integer division for the average.** In Java and C++, `(a + b) / 2` on ints truncates 4.5 to 4.
  Divide by `2.0`. In Python, `/` is right and `//` is the bug.
- **Mixing up `half`.** With `(m + n + 1) // 2` the lower half holds the extra value, and an odd
  median is `max` of the lower side. With `(m + n) // 2` the upper half holds it, and the odd
  median is `min` of the upper side. Either works; mixing them returns a neighbor of the median.
- **Sentinels in typed languages.** Values here are within ±10^6, so `Integer.MIN_VALUE` and
  `Integer.MAX_VALUE` are safe stand-ins. If values could be anything, check the index instead of
  relying on a value no input can reach.
- **[Test](#/algo/learn/approach/test-it)** an empty array, a total of 1 and 2, one array entirely
  before the other, and both parities.
- **Follow-up: the k-th smallest** of two sorted arrays: the same split search with
  `half = k`, or the discard method above.
- **Follow-up: a stream of numbers**, with the median asked after each one: keep the lower half in
  a max-heap and the upper half in a min-heap, balanced to within one value. See
  [heaps](#/algo/learn/patterns/heaps-and-top-k).
- **Follow-up: one unsorted array.** Quickselect finds the middle in O(n) on average.
- **Follow-up: k sorted arrays.** Binary-search the median's **value** instead, counting values at
  or below a guess with one bisect per array: O(k log n log R) for a value range of size R.
