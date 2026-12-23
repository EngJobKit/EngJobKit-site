class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        # Read and write pointers. The k-th non-zero number belongs at index k, so `write` is the
        # next slot for a non-zero, and `read` scans every element once.
        # Invariant: nums[:write] holds the non-zeros seen so far, in their original order, and
        # nums[write:read] holds only zeros.
        write = 0
        for read in range(len(nums)):
            if nums[read] != 0:
                # nums[write] is a zero (or this same element, if no zero has been seen yet), so
                # the swap moves the non-zero forward and the zero back to where it came from.
                nums[write], nums[read] = nums[read], nums[write]
                write += 1
        # Nothing to return: the tests read nums itself.
