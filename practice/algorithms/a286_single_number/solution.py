class Solution:
    def singleNumber(self, nums: list[int]) -> int:
        # XOR (^) compares numbers bit by bit: a result bit is 1 where the two bits differ.
        # So x ^ x == 0 (a number cancels itself), x ^ 0 == x, and the order doesn't matter.
        # XOR everything together: each pair cancels wherever its two copies are, and only the
        # single number is left. Negative numbers work too, since their bits cancel the same way.
        result = 0
        for x in nums:
            result ^= x
        return result
