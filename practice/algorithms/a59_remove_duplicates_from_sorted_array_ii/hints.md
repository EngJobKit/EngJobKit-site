**Hint 1.** Build the answer at the front of the array with two indices: `read` visits every
element, and `write` is where the next kept element goes. Each kept element is copied once.

**Hint 2.** When is an element one copy too many? The array is sorted, so all copies of a value
are adjacent, both in the input and in the answer you're building.

**Hint 3.** A value already has two copies in the answer exactly when it equals the element two
slots back in the answer, `nums[write - 2]`. Elements in between can only be equal to it too.

**Hint 4.** Keep `x` if `write < 2` or `x != nums[write - 2]`. Compare with the answer, not with
`nums[read - 2]`: earlier writes may have overwritten the input there.
