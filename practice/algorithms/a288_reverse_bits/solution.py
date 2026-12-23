class Solution:
    def reverseBits(self, n: int) -> int:
        result = 0
        # Exactly 32 steps, even after n runs out of 1s: n's leading zeros must become the
        # result's trailing zeros. Stopping when n reaches 0 would reverse 1 into 1, not 2**31.
        for _ in range(32):
            # Pop n's lowest bit and push it onto the right end of result. The first bit popped
            # (bit 0) is pushed first, so 31 more shifts carry it up to bit 31; the last bit
            # popped (bit 31) lands in bit 0.
            result = (result << 1) | (n & 1)
            n >>= 1
        return result  # 32 bits pushed, so it is below 2**32: no masking needed
