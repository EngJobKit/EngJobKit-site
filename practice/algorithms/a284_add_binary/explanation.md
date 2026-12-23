## Understand the problem

This is column addition, in base 2. Each column adds a digit of `a`, a digit of `b` and the carry
from the column to its right, so its total is 0, 1, 2 or 3:

| total | digit written | carry out |
|---|---|---|
| 0 | 0 | 0 |
| 1 | 1 | 0 |
| 2 | 0 | 1 |
| 3 | 1 | 1 |

The digit is `total % 2` and the carry `total // 2`: the same rule as in decimal, with 2 in place
of 10. Edge cases worth saying out loud (and [testing](#/algo/learn/approach/test-it) at the end):

- **Different lengths**: `"1"` and `"1111111"`. The shorter one runs out first.
- **A carry out of the top column** adds a digit: `"1" + "1"` is `"10"`.
- **Zero**: `"0" + "0"` is `"0"`, and `"0" + "101"` is `"101"`. The output has no leading zeros.
- **Long inputs**: 10,000 digits is a number far beyond 64 bits.

## Brute force: convert, add, convert back

Python's integers have no size limit, so the shortest answer is one line:

```python
def add_binary(a: str, b: str) -> str:
    return bin(int(a, 2) + int(b, 2))[2:]  # bin(17) is "0b10001": drop the "0b"
```

It's O(n) for n digits and fast, so the tests here, which can only compare outputs, accept it.
In an interview it's worth mentioning, but it dodges the question. The interviewer wants to see the
addition itself, and in Java or C++ the shortcut doesn't exist: `Long.parseLong(a, 2)` and
`stoll(a, nullptr, 2)` fail beyond 63 digits, and the tests of 70 and 10,000 digits catch that.
Java's `BigInteger` would work, and is the honest equivalent of the Python line.

## The key insight: add column by column from the right

Put one index at the end of each string. At each step, add the two digits under the indices and
the carry, write `total % 2`, keep `total // 2` as the next carry, and move both indices one place
left. A string that has run out contributes 0. Here is Example 1, `"1011" + "110"`:

```grid
rowlabels: carry a b sum
collabels: 4 3 2 1 0
_ _ _ _ 0
_ 1 0 1 1
_ _ 1 1 0
_ _ _ _ 1
highlight: 1,4 2,4 3,4
caption: column 0: 1 + 0 + carry 0 = 1, write 1, carry 0
---
rowlabels: carry a b sum
collabels: 4 3 2 1 0
_ _ _ 0 0
_ 1 0 1 1
_ _ 1 1 0
_ _ _ 0 1
highlight: 1,3 2,3 3,3
caption: column 1: 1 + 1 + 0 = 2, write 0, carry 1
---
rowlabels: carry a b sum
collabels: 4 3 2 1 0
_ _ 1 0 0
_ 1 0 1 1
_ _ 1 1 0
_ _ 0 0 1
highlight: 1,2 2,2 3,2
caption: column 2: 0 + 1 + 1 = 2, write 0, carry 1
---
rowlabels: carry a b sum
collabels: 4 3 2 1 0
_ 1 1 0 0
_ 1 0 1 1
_ _ 1 1 0
_ 0 0 0 1
highlight: 1,1 3,1
caption: column 3: b has run out, so 1 + 0 + 1 = 2, write 0, carry 1
---
rowlabels: carry a b sum
collabels: 4 3 2 1 0
1 1 1 0 0
_ 1 0 1 1
_ _ 1 1 0
1 0 0 0 1
highlight: 0,0 3,0
caption: both have run out, but the carry is 1: write it. The sum is 10001
```

The loop condition says all of that: keep going while `a` has digits, or `b` has digits, or the
carry is 1. One index per string, both moving the same way, is the
[one-per-sequence](#/algo/learn/patterns/same-direction-and-one-per-sequence) shape of two
pointers.

The digits come out lowest first, but strings are written highest first. Strings are immutable in
Python and Java (see [strings](#/algo/learn/data-structures/strings)), so `result = digit +
result` copies the whole result on every step: O(n²) in all. Appending to a list and reversing it
once at the end keeps it O(n).

## The solution

```solution
```

**Why it works.** After processing column `k`, the digits written are exactly the lowest `k + 1`
digits of the sum, and `carry` is what column `k` passes up: that's how column addition works, in
any base. When both strings are exhausted and the carry is 0, nothing more can change the sum.

**What to watch for.** `int(a[i])` turns the character into 0 or 1. In Java and C++,
`a.charAt(i) - '0'` does the same by subtracting character codes (`'0'` is 48 and `'1'` is 49).
The loop condition includes `carry`, which handles the extra top digit without a special case
after the loop.

## Complexity

- **Time: O(max(m, n))** for strings of lengths m and n: one step per column, plus one for a final
  carry, and one reversal.
- **Space: O(max(m, n))** for the result, which can't be avoided; nothing else grows.

## Pitfalls and variations

- **Losing the final carry.** Stopping when both strings run out turns `"1" + "1"` into `"0"`.
- **Indexing from the left.** `a[0]` is the highest digit. Adding `a[i]` and `b[i]` for the same
  `i` lines up the wrong columns when the lengths differ.
- **Parsing into a fixed-size integer** in Java or C++: it overflows (or throws) past 63 digits.
- **Add Strings (decimal).** The same loop with `% 10` and `// 10`.
- **Two numbers as linked lists, lowest digit first.** The same loop again, walking two lists
  instead of two indices, and building the result list as you go: no reversal needed.
- **Plus One.** Add 1 to a number stored as a list of decimal digits: the carry runs through the
  trailing 9s.
- **The hardware view.** One column is a *full adder*: the digit is `x ^ y ^ carry` and the carry
  out is 1 when at least two of the three are 1, `(x & y) | (carry & (x ^ y))` (see
  [bit manipulation](#/algo/learn/data-structures/bit-manipulation)). Adding whole integers
  without `+` uses the same idea in parallel: `x ^ y` adds every column without carries and
  `(x & y) << 1` is the carries, repeated until there are none.
- **Multiply Strings.** Multiply two decimal strings digit by digit into an array of
  `len(a) + len(b)` places, then propagate the carries.
