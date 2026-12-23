class Solution:
    def myPow(self, x: float, n: int) -> float:
        # x^-n = (1/x)^n, so a negative power becomes a positive one. Python's ints never
        # overflow; in Java or C++, -n overflows for n = -2^31 unless n is 64 bits wide first.
        if n < 0:
            x, n = 1 / x, -n

        # Fast exponentiation over the bits of n, lowest first. 13 is 1101 in binary, so
        # x^13 = x^8 * x^4 * x^1. `power` runs through x, x^2, x^4, x^8, ... (each the square of
        # the one before), and each power whose bit is set in n is multiplied into the result.
        # That is one or two multiplications per bit: about 31 bits, not 2 billion steps.
        result = 1.0
        power = x
        while n:
            if n & 1:  # this bit of n is set: x^(2^i) is part of x^n
                result *= power
            power *= power  # x^(2^i) -> x^(2^(i+1))
            n >>= 1  # move on to the next bit
        return result
