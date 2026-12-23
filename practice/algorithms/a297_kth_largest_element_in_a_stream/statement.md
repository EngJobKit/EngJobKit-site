Numbers arrive one at a time, and after each one you must report the k-th largest number seen so
far. Write the class `KthLargest`:

- `KthLargest(k, nums)` remembers `k` and starts the stream with the numbers in `nums`.
- `add(val)` adds `val` to the stream and returns the k-th largest number in it, counting
  everything added so far, `nums` included.

Equal numbers count separately: in `[8, 8, 3]` the largest is 8, the second largest is also 8,
and the third largest is 3. Once `add` has added its number, the stream always holds at least `k`
numbers.

Aim for O(log k) per `add`.

**Example 1**

```
KthLargest(3, [7, 2, 9, 4])
add(5)    → 5
add(1)    → 5
add(10)   → 7
add(8)    → 8
add(7)    → 8
```

After `add(5)` the three largest are 9, 7 and 5, so the third largest is 5. The 1 is too small
to change that. 10 pushes 5 out of the top three (10, 9, 7), and 8 pushes out 7. The last 7 is
smaller than all of the top three (10, 9, 8), so the answer stays 8.

**Example 2**

```
KthLargest(2, [6])
add(3)    → 3
add(3)    → 3
add(8)    → 6
```

`nums` holds only one number, so the first `add` completes the two. After the second 3 the
stream is 6, 3, 3: the second largest is still 3.

**Example 3**

```
KthLargest(1, [])
add(-4)   → -4
add(-9)   → -4
add(0)    → 0
```

With `k = 1` the answer is the largest number so far.

**Constraints**

- `1 <= k <= 10^4`
- `k - 1 <= len(nums) <= 2 * 10^4`
- `-10^4 <= nums[i], val <= 10^4`
- At most 10^4 calls to `add`.
