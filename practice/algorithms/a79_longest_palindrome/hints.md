**Hint 1.** You're choosing letters, not a substring, so their order in `s` doesn't matter. What
does a palindrome look like if you fold it in half?

**Hint 2.** Every letter except possibly the middle one has a mirror partner with the same letter.
So a palindrome is a set of matching pairs, plus at most one extra letter in the middle.

**Hint 3.** A letter that appears `c` times gives `c // 2` pairs, which is `2 * (c // 2)` letters of
the palindrome. Count the letters with a dict.

**Hint 4.** Add up the pairs. If any letter has a count that's odd, one of its leftover letters can
go in the middle: add 1, once, no matter how many letters have odd counts.
