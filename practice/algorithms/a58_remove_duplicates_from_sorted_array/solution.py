class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        # The array is sorted, so copies of a value sit next to each other. A value is new
        # exactly when it differs from the last value kept, nums[write - 1].
        write = 1  # nums[0] is always kept (the array has at least one element)
        for read in range(1, len(nums)):
            if nums[read] != nums[write - 1]:
                nums[write] = nums[read]  # write <= read, so nothing unread is overwritten
                write += 1
        return write  # nums[:write] holds each value once, in increasing order
