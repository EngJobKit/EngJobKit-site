**Hint 1.** Settle the easy cases first. Can a negative number ever be a palindrome? What about a
number that ends in 0?

**Hint 2.** With a string, compare it with its reverse, or walk two pointers inward from both ends.
Without one, `x % 10` is the last digit and `x // 10` drops it. How would you build the reversed
number from those?

**Hint 3.** Reversing the whole number works in Python, but in Java or C++ the reverse of
1,999,999,999 doesn't fit in an int. You only need half: move digits from the end of `x` onto a
second number until it is at least as large as what is left of `x`.

**Hint 4.** Then the two halves must match. With an even number of digits they are equal
(1221 gives 12 and 12). With an odd number, the second half also holds the middle digit, which
pairs with itself: drop it with `// 10` (12321 gives 12 and 123).
