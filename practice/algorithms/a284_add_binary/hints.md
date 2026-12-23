**Hint 1.** Add the way you would on paper, starting from the rightmost digit of each string. In
binary each column adds two digits and a carry, so its total is between 0 and 3.

**Hint 2.** A total of 0 or 1 writes that digit and carries 0. A total of 2 writes 0 and carries 1,
and 3 writes 1 and carries 1. In general: write `total % 2`, carry `total // 2`.

**Hint 3.** The strings can have different lengths. Walk an index down each one and treat a string
that has run out as a 0 digit. Don't stop when both are used up if a carry is left over.

**Hint 4.** The digits come out lowest first. Append them to a list and reverse it once at the end;
adding each digit to the front of a string copies the whole string every time.
