MASK = 0xFFFFFFFF  # 32 ones: x & MASK keeps the low 32 bits of x
INT_MAX = 0x7FFFFFFF  # the largest 32-bit signed int; above it, bit 31 (the sign bit) is set


class Solution:
    def getSum(self, a: int, b: int) -> int:
        # Java and C++ ints have exactly 32 bits, and a carry out of the top bit disappears.
        # Python's ints have no fixed width, and a negative one behaves as if it had infinitely
        # many 1s on the left, so a carry would run left forever. Masking every value to 32 bits
        # makes Python behave like the fixed-width machine. -12 becomes 0xFFFFFFF4: the same
        # 32 bits as -12 in Java, read as an unsigned number.
        a &= MASK
        b &= MASK
        while b:
            # XOR adds each column on its own and drops the carries. AND marks the columns where
            # both bits are 1, and each of those sends a carry one column to the left.
            carry = ((a & b) << 1) & MASK  # the mask drops a carry out of bit 31
            a ^= b  # the sum without the carries
            b = carry  # the carries still to add: the loop adds them to a the same way
        # a holds the sum's 32 bits. With bit 31 clear, it is a non-negative number already.
        # With bit 31 set, the 32-bit number is negative: a ^ MASK flips the low 32 bits, then ~
        # flips every bit, the infinitely many above included. The low 32 bits come back as they
        # were, and all the bits above become 1s, which is how Python stores a negative number.
        # (a - 2**32 gives the same value, but it uses the operator we're avoiding.)
        return a if a <= INT_MAX else ~(a ^ MASK)
