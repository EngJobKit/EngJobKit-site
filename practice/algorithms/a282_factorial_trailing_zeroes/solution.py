class Solution:
    def trailingZeroes(self, n: int) -> int:
        # Every trailing zero is a factor 10 = 2 * 5 of n!. Among 1..n there are always more
        # factors of 2 than of 5, so the number of 10s is the number of 5s.
        # Each multiple of 5 gives one 5, each multiple of 25 a second one, each multiple of 125
        # a third... so the answer is n // 5 + n // 25 + n // 125 + ...
        zeros = 0
        while n:
            # (n // 5) // 5 == n // 25, so dividing n by 5 again and again produces the terms
            # n // 5, n // 25, n // 125... in turn, and never builds a power of 5 that could
            # overflow in a language with fixed-size integers.
            n //= 5
            zeros += n
        return zeros
