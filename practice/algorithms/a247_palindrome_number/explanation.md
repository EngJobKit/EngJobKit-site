## Understand the problem

A number is a palindrome when its decimal digits read the same in both directions: the first digit
matches the last, the second matches the second to last, and so on. For 4554, 4 matches 4 and 5
matches 5.

Two kinds of numbers fail before any digit is compared:

- **Negative numbers.** `-88` starts with a minus sign and ends with a digit. No negative number is
  a palindrome.
- **Numbers that end in 0**, other than 0 itself. Backwards, 560 starts with 0, and no number is
  written with a leading zero.

And two kinds pass at once: 0 and any single digit.

## Brute force: compare as a string

Write the number out and compare it with its reverse:

```python
def is_palindrome(x: int) -> bool:
    s = str(x)
    return s == s[::-1]
```

The minus sign takes care of itself, since `"-88"[::-1]` is `"88-"`. The same check without
building a reversed copy is [two pointers](#/algo/learn/patterns/two-pointers), one from each end,
moving inward while the characters match. With d digits, either way is O(d) time and O(d) space
for the string. That is a fine answer. The follow-up asks for the same without a string.

## The key insight: reverse half of the number

Arithmetic gives the digits from the right: `x % 10` is the last digit and `x // 10` drops it. So
we can build the reversed number digit by digit, `back = back * 10 + x % 10`, and compare.

Reversing **all** of `x` is fine in Python but breaks in Java and C++, where the reverse of
1,999,999,999 is 9,999,999,991, too big for a 32-bit int. And it does twice the work needed.
Instead, move digits from `x` to `back` only until `back` is at least as large as what is left of
`x`. At that point `x` holds the front half and `back` holds the back half, reversed:

```grid
collabels: front back
rowlabels: start "step 1" "step 2" "step 3"
12321 0
1232 1
123 12
12 123
highlight: 3,0 3,1
caption: back passed front: drop its middle digit, 123 // 10 = 12 = front
```

With an even number of digits the halves come out the same length, and a palindrome leaves them
equal: 4554 gives 45 and 45. With an odd number, `back` also holds the middle digit, which has no
partner to match, so compare against `back // 10`. A number that isn't a palindrome fails both
comparisons:

```grid
collabels: front back
rowlabels: start "step 1" "step 2"
1231 0
123 1
12 13
highlight: 2,0 2,1
caption: 12 is neither 13 nor 1: not a palindrome
```

## The solution

```solution
```

**Why it works.** `back` is built from the last digits of `x`, the first of which isn't 0 (the
trailing-zero check made sure), so after k steps `back` has exactly k digits and `x` has d - k.
Wherever the loop stops, `x == back` can only hold if both have d/2 digits and the front mirrors
the back, and `x == back // 10` only if `back` has one digit more (the middle one) and the rest
mirror. Either way the number is a palindrome. Conversely, for a palindrome the front always
mirrors the back, so `x` stays larger than `back` exactly while it has more digits, and the loop
stops in the middle: after d/2 steps when d is even, (d + 1)/2 when it is odd.

**The trailing-zero check matters.** Without it, 10 goes wrong: the loop moves the 0 to `back`
(still 0), then the 1, leaving `x = 0` and `back = 1`, and `x == back // 10` says `True`. The zero
vanished because a leading zero in `back` doesn't count as a digit.

## Complexity

- **Time: O(d)**, where d is the number of digits, about log₁₀ |x|: at most 10 digits here, of
  which the loop handles about half.
- **Space: O(1)**: two integers, no string.

Both versions run in microseconds on a 10-digit number, so no time limit separates them, and the
tests can't see whether you made a string. The interviewer asking the follow-up wants the half
reversal and the reasons for it: no string and no overflow.

## Pitfalls and variations

- **Forgetting negatives** or the trailing-zero case (10 answers `True`, as above).
- **Reversing the whole number in Java or C++** overflows for inputs like 1,999,999,999. Use a
  `long`, or reverse only half.
- **Comparing digit lists built with `x % 10`** works, but stores all d digits: the string version
  in disguise.
- **Follow-up: Valid Palindrome.** A sentence instead of a number, skipping punctuation and case:
  two pointers moving inward, each skipping characters that aren't letters or digits.
- **Follow-up: Palindrome Linked List.** The same idea in another form: find the middle with
  [fast and slow pointers](#/algo/learn/patterns/fast-and-slow-pointers), reverse the second half,
  and compare it with the first.
- **Follow-up: Reverse Integer.** Reverse the whole number, but return 0 when the result doesn't
  fit in 32 bits: check before each `back * 10 + digit` whether it would pass the limit.
