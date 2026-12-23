## Understand the problem

The algorithm is spelled out in the statement; the difficulty is in the inputs that the steps
handle only implicitly. This problem is mostly a test of
[clarifying and working examples](#/algo/learn/approach/clarify-and-work-examples) before coding:

| `s` | Answer | Why |
|---|---|---|
| `"   -0072 apples"` | -72 | spaces, sign, digits, then stop |
| `"+15.9kg"` | 15 | `.` ends the digits |
| `"volume 11"` | 0 | a letter before any digit |
| `""`, `"   "`, `"+"` | 0 | the string ends before any digit |
| `"+-12"`, `"- 12"` | 0 | after one sign, the next character must be a digit |
| `" +0 123"` | 0 | the digits stop at the space; `123` is never read |
| `"2147483647"` | 2147483647 | exactly 2^31 - 1 |
| `"2147483648"` | 2147483647 | one too big: clamped |
| `"-2147483648"` | -2147483648 | exactly -2^31: fits, though its magnitude doesn't fit as a positive |
| `"-2147483649"` | -2147483648 | one too small: clamped |
| `"000...00042"` (200 characters) | 42 | many digits, small value |

Questions worth asking: is "whitespace" only the space character (here, yes, so `strip()` is the
wrong tool), and what about `"1e5"` (no exponents: the answer is 1)?

## Brute force: let the library parse

Python can do most of this with a regular expression and `int`, which handles any length:

```python
import re


def myAtoi(self, s: str) -> int:
    match = re.match(r" *([+-]?[0-9]+)", s)
    if not match:
        return 0
    return max(-(2**31), min(2**31 - 1, int(match.group(1))))
```

It is correct and O(n), and with at most 200 characters there is no slow approach to reject, so the
tests check correctness only. But it hides exactly what the problem asks you to show: the scan and
the overflow handling. In Java, `Integer.parseInt` throws on overflow, and the 64-bit `long`
overflows too once there are about 19 digits. An interviewer will ask for the parser by hand.

## The key insight: one pass, and check for overflow before it happens

The steps form a tiny state machine, and an index that only moves forward is enough to run it:

```mermaid
stateDiagram-v2
  [*] --> Spaces
  Spaces --> Spaces: space
  Spaces --> Sign: a sign, + or -
  Spaces --> Digits: digit
  Sign --> Digits: digit
  Digits --> Digits: digit
  Spaces --> [*]: anything else, or the end
  Sign --> [*]: anything else, or the end
  Digits --> [*]: anything else, or the end
```

On `"   -0072 apples"`:

```array
label: s
values: _ _ _ - 0 0 7 2 _ a p p l e s
pointers: i=3
dim: 0..2
caption: skip the three spaces: i stops on "-", so sign = -1
---
label: s
values: _ _ _ - 0 0 7 2 _ a p p l e s
pointers: i=6
highlight: 4 5
dim: 0..3
caption: digits 0, 0: result = 0 * 10 + 0 = 0, twice
---
label: s
values: _ _ _ - 0 0 7 2 _ a p p l e s
pointers: i=8
highlight: 4..7
dim: 0..3
caption: then 7 and 2: result 7, then 72. A space is not a digit: stop, -72
```

**Overflow.** The number is built as `result = result * 10 + d`. With 32-bit integers, that line
itself overflows when the true value passes 2^31 - 1, and the wrapped-around value is garbage (in
C++ it is undefined behavior). Clamping afterwards is too late, so check first. The update stays
within range exactly when

`result * 10 + d <= INT_MAX`, that is, `result <= (INT_MAX - d) // 10`,

and every number in that check fits in 32 bits. (The integer division is safe: `result` is a whole
number, so it is at most `(INT_MAX - d) / 10` exactly when it is at most the rounded-down value.)

| Digits read | `result` before | `d` | `(INT_MAX - d) // 10` | Check |
|---|---|---|---|---|
| `"2147483647"` | 214748364 | 7 | 214748364 | fits: result becomes 2147483647 |
| `"2147483648"` | 214748364 | 8 | 214748363 | too big: clamp |

The sign is applied at the end, so `result` holds the magnitude. A negative number can be one
larger in magnitude (2^31) than any positive one, but that needs no special case: when the check
fires for a negative number, its magnitude is at least 2^31, so the answer is -2^31, whether exact
(`"-2147483648"`) or clamped (`"-2147483649"`).

## The solution

```solution
```

The Python version uses the same check, though Python's integers never overflow, because that
check is the point of the exercise; it also stops reading as soon as the answer is known to be
clamped, so 200 nines cost 10 steps.

## Complexity

- **Time: O(n)**: each character is looked at once at most, and the digit loop ends within 11
  significant digits (plus any leading zeros), because an 11-digit magnitude can't fit.
- **Space: O(1)**: an index, the sign and the result.

## Pitfalls and variations

- **`str.isdigit()` and `\d`** accept other Unicode digits, such as `"²"` and Arabic-Indic digits,
  which `ord(ch) - ord("0")` turns into nonsense. Compare with `"0" <= ch <= "9"`.
- **Counting digits to detect overflow** ("more than 10 digits means too big") fails on leading
  zeros: `"00000000000042"` is 42.
- **Using a `long` and clamping at the end** works in Java and C++ only if you also stop reading
  digits once the value passes the range; 20 nines overflow a 64-bit integer too.
- **`strip()`** also removes tabs and newlines, which these rules don't skip.
- **Negating `INT_MIN`**: computing `-result` when `result` is -2^31 overflows. Accumulating the
  magnitude and clamping on the check avoids ever holding 2^31.
- **Strict parsing** (a follow-up): reject anything other than an optional sign and digits, as
  `Integer.parseInt` does: the same loop, failing instead of stopping.
- **Decimals and exponents** ("is this a valid number?"): more states in the same machine, for the
  dot, the digits after it, `e`, and the exponent's own sign and digits.
- **Report where parsing stopped**, as C's `strtol` does with its end pointer: return `i` too.
