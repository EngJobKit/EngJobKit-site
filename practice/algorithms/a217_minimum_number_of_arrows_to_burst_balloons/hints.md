**Hint 1.** Think about the balloon that **ends first**. Some arrow has to burst it, so that arrow
is at or before its right end. Where should that arrow go to burst as many other balloons as
possible?

**Hint 2.** As far right as it can: exactly at that balloon's right end. Moving it left can only
lose balloons, because every other balloon ends at or after that point.

**Hint 3.** Sort the balloons by right end. Shoot at the first one's end, skip every balloon that
starts at or before that arrow (it's burst), and shoot the next arrow at the end of the first
balloon that starts after it.

**Hint 4.** One pass with one variable, the last arrow's position, is enough. Watch out for the
values: they cover nearly the whole 32-bit range, so in Java or C++ don't sort with
`a[1] - b[1]`, which overflows.
