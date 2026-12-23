class Solution:
    def singleNumber(self, nums: list[int]) -> int:
        result = 0
        for bit in range(32):
            # How many numbers have this bit set? A value that appears three times adds 0 or 3
            # to the count, so the count modulo 3 is the single number's bit.
            # For a negative x, Python's >> copies the sign bit in from the left, so
            # (x >> bit) & 1 reads bit 31 the way Java and C++ store it: 1 for a negative number.
            count = sum((x >> bit) & 1 for x in nums)
            if count % 3:
                result |= 1 << bit
        # result now holds the single number's 32 bits. In Java or C++, bit 31 set means the
        # int is negative. In Python, 1 << 31 is just 2^31, a large positive number, so read
        # bit 31 as the sign ourselves: the 32-bit pattern of a negative x is x + 2^32.
        if result >= 1 << 31:
            result -= 1 << 32
        return result
