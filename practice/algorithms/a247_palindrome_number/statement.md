Return `True` if the integer `x`, written in decimal, reads the same from left to right as from
right to left, and `False` otherwise. A minus sign is part of how the number is written.

**Example 1**

```
Input:  x = 4554
Output: True
```

Backwards it is still 4554.

**Example 2**

```
Input:  x = -88
Output: False
```

Written backwards, `-88` becomes `88-`, which is not the same.

**Example 3**

```
Input:  x = 560
Output: False
```

Backwards it reads `065`. No number other than 0 is written with a leading zero, so a number that
ends in 0 can't be a palindrome.

**Constraints**

- `-2^31 <= x <= 2^31 - 1`

**Follow-up:** can you solve it without converting `x` to a string? The tests can't tell, but an
interviewer may ask.
