**Hint 1.** The array is sorted and has no repeats. If `x + 1` is in the array at all, where must
it be?

**Hint 2.** Right after `x`. So each range is a contiguous stretch of the array where every number
is one more than the number before it. A gap (a difference bigger than 1) ends a range.

**Hint 3.** Walk the array with two indices: where the current range started, and how far it
reaches. Extend while the next number is exactly one more than the current one.

**Hint 4.** When the range can't be extended, write it out (`"a"` if it holds one number,
`"a->b"` otherwise) and start the next range at the next index. Make sure the last range is
written out too.
