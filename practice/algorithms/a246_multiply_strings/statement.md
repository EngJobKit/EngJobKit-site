`num1` and `num2` are non-negative whole numbers written as strings of decimal digits. Return their
product, also written as a string of digits.

Do the arithmetic on the digits yourself: don't turn either whole string into a number (with
`int()`, a big-integer type such as Java's `BigInteger`, or anything similar). In Python that would
make the problem one line, so the tests can't check the rule, but an interviewer will. Converting
one digit at a time is fine.

**Example 1**

```
Input:  num1 = "12", num2 = "34"
Output: "408"
```

12 × 34 = 408.

**Example 2**

```
Input:  num1 = "7", num2 = "0"
Output: "0"
```

Anything times zero is zero, written as a single `"0"`.

**Example 3**

```
Input:  num1 = "456", num2 = "78"
Output: "35568"
```

On paper: 456 × 8 = 3,648 and 456 × 7 = 3,192, shifted one place left, and
3,648 + 31,920 = 35,568.

**Constraints**

- `1 <= len(num1), len(num2) <= 200`
- `num1` and `num2` consist of digits only.
- Neither has leading zeros, except the number 0 itself, written `"0"`.
