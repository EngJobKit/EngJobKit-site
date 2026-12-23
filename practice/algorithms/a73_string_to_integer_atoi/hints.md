**Hint 1.** Follow the steps literally with one index `i` that only moves forward: a loop that skips
spaces, an `if` for one optional sign, then a loop over digits. Check `i < len(s)` before every
read: the string can be empty, or end right after the spaces or the sign.

**Hint 2.** Build the number from its digits: `result = result * 10 + digit`, where `digit` is
`ord(ch) - ord("0")`. Keep the sign separately and accumulate the magnitude.

**Hint 3.** In a language with 32-bit integers, `result * 10 + digit` can overflow before you get a
chance to clamp, and with 200 digits even a 64-bit integer overflows. So check *before* you
update: the new value would pass 2^31 - 1 exactly when `result > (2^31 - 1 - digit) // 10`.

**Hint 4.** When that check fires, return 2^31 - 1 for a positive sign and -2^31 for a negative one.
The same check is right for negatives: a negative magnitude above 2^31 - 1 is at least 2^31, and
-2^31 is either the exact answer or the clamped one. Otherwise, return `sign * result`.
