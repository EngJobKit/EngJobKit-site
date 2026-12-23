class Solution:
    def minFlips(self, a: int, b: int, c: int) -> int:
        # OR works column by column, and a flip touches one column, so each bit position can be
        # fixed on its own: the answer is the sum of the cheapest fix for every column.
        flips = 0
        # Run until all three are 0, not just c: a 1 in a or b above c's highest bit must still
        # be cleared.
        while a or b or c:
            bit_a, bit_b, bit_c = a & 1, b & 1, c & 1  # the lowest column
            if bit_c:
                # c wants a 1 here: one 1 among a and b is enough. If both are 0, set one.
                if not (bit_a or bit_b):
                    flips += 1
            else:
                # c wants a 0 here: every 1 in a or b must be cleared, which can take two flips.
                flips += bit_a + bit_b
            # Move on to the next column.
            a >>= 1
            b >>= 1
            c >>= 1
        return flips
