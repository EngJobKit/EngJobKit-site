class Solution:
    def hammingWeight(self, n: int) -> int:
        # n - 1 flips the lowest 1 bit of n to 0 and every 0 below it to 1, and leaves the
        # higher bits alone. So n & (n - 1) is n with its lowest 1 bit cleared: 10110 becomes
        # 10100. Clearing one 1 per step, the loop runs once per 1 bit, not once per bit.
        count = 0
        while n:  # n is never negative here; a negative Python int would never reach 0
            n &= n - 1
            count += 1
        return count
