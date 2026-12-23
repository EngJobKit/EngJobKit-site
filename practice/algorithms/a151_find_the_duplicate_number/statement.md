You are given an array `nums` of `n + 1` integers, each between 1 and `n` inclusive. Exactly one
value appears more than once (it may appear two times or many more); every other value appears
at most once. Return the value that repeats.

The interviewer adds three rules: don't modify `nums`, use only O(1) extra space, and do better
than O(n²) time. The tests can only check the value you return, so they can't tell whether you
kept the first two rules. Keep them anyway: they are the whole point of the question.

**Example 1**

```
Input:  nums = [4, 6, 5, 1, 3, 2, 3]
Output: 3
```

```array
label: nums
values: 4 6 5 1 3 2 3
highlight: 4 6
caption: seven values between 1 and 6: 3 is the one stored twice
```

**Example 2**

```
Input:  nums = [2, 2, 2, 2]
Output: 2
```

Here `n = 3` and the repeated value fills every slot. The values 1 and 3 don't appear at all,
which is allowed.

**Example 3**

```
Input:  nums = [1, 1]
Output: 1
```

**Constraints**

- `1 <= n <= 10^5`
- `nums.length == n + 1`
- `1 <= nums[i] <= n`
- Exactly one value appears two or more times.
