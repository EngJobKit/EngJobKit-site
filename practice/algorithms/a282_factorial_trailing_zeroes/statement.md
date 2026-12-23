`n!`, read "n factorial", is the product of the whole numbers from 1 to `n`: `5! = 1 × 2 × 3 × 4 × 5
= 120`. By definition `0! = 1`.

Given `n`, return how many zeros `n!` ends with when it is written out in decimal.

**Example 1**

```
Input:  n = 12
Output: 2
```

12! is 479,001,600, which ends in two zeros. The zeros inside the number don't count.

```array
label: 12!
values: 4 7 9 0 0 1 6 0 0
highlight: 7 8
indices: false
caption: only the zeros at the end count
```

**Example 2**

```
Input:  n = 4
Output: 0
```

4! is 24.

**Example 3**

```
Input:  n = 26
Output: 6
```

26! is 403,291,461,126,605,635,584,000,000, a 27-digit number ending in six zeros.

**Constraints**

- `0 <= n <= 10^4`

**Follow-up:** 10^4! has more than 35,000 digits. Can you find the answer without computing `n!`,
in O(log n) time?
