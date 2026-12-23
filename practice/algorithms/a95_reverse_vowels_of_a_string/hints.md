**Hint 1.** One simple approach: collect the vowels in order, then walk the string again and
replace each vowel with the next one taken from the *end* of that list. That is correct and O(n).
Can you do it without the extra list, in one pass?

**Hint 2.** Reversing an array swaps the first item with the last, the second with the second to
last, and so on, with two pointers moving toward each other. Here, the pointers should skip
anything that isn't a vowel.

**Hint 3.** Put `lo` at the start and `hi` at the end. Move `lo` right until it is on a vowel and
`hi` left until it is on a vowel, then swap them and move both inward. Stop when they meet.

**Hint 4.** Strings can't be changed in place in Python or Java: copy `s` into a list of characters
(a `char[]` in Java), swap there, and join it back once at the end. Check vowels against a set
holding both cases, `set("aeiouAEIOU")`.
