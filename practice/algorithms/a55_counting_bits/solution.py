class Solution:
    def countBits(self, n: int) -> list[int]:
        counts = [0] * (n + 1)  # counts[0] = 0 is the base case: 0 has no 1s
        for i in range(1, n + 1):
            # i >> 1 is i without its last bit. It is smaller than i, so its count is already
            # known. The dropped bit, i & 1, adds one more if it is a 1.
            counts[i] = counts[i >> 1] + (i & 1)
        return counts
