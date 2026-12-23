Given a list of non-negative integers `nums`, arrange them in the order that makes the largest
possible number when their digits are written one after another. Return that number as a string,
since it can be much too large for an integer type.

The result must not have leading zeros: if the number is zero, return `"0"`.

**Example 1**

```
Input:  nums = [5, 50, 56]
Output: "56550"
```

56 goes first, then 5, then 50. Putting 5 before 56 would give "55650", which is smaller.

**Example 2**

```
Input:  nums = [12, 121]
Output: "12121"
```

"12" + "121" = "12121" beats "121" + "12" = "12112", even though 121 is the larger number.

**Example 3**

```
Input:  nums = [0, 0, 0]
Output: "0"
```

Every order gives "000", which is the number zero.

**Example 4**

```
Input:  nums = [9, 87, 8, 0]
Output: "98870"
```

8 goes before 87 because "887" > "878".

```array
label: order
values: 9 8 87 0
caption: the pieces in the best order: 9 | 8 | 87 | 0 reads 98870
```

**Constraints**

- `1 <= len(nums) <= 100`
- `0 <= nums[i] <= 10^9`
