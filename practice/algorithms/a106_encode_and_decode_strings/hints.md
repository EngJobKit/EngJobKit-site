**Hint 1.** Joining with a separator, `",".join(strs)`, fails as soon as a string contains the
separator: `["a,b", "c"]` and `["a", "b,c"]` both become `"a,b,c"`. Since any character can appear,
no separator is safe on its own. It also can't tell `[]` from `[""]`.

**Hint 2.** One fix is escaping, as CSV and string literals do: mark every separator that is part
of the data, and also escape the escape character itself. It works, but the decoder has to read
every character carefully. Is there a way to never look inside the data at all?

**Hint 3.** Put each string's **length** in front of it. If the decoder knows a string has 5
characters, it takes the next 5, whatever they are. The remaining question is how the decoder
knows where the length itself ends, since lengths have different numbers of digits.

**Hint 4.** End each length with a marker: `"5#hello"`. A length contains only digits, so the
first `#` after the start of a length ends it, even if the strings are full of `#`. Decode by
reading digits up to `#`, taking that many characters, and jumping past them to the next length.
