class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        # Build the answer at the front: nums[:write] is what we keep. The array is sorted, so
        # a value already has two copies in the answer exactly when it equals nums[write - 2],
        # the element two places back in the answer (not in the original array, which the
        # writes may have overwritten).
        write = 0
        for x in nums:
            if write < 2 or x != nums[write - 2]:
                nums[write] = x  # write <= the read position, so nothing unread is lost
                write += 1
        return write  # nums[:write] holds each value at most twice, in order
