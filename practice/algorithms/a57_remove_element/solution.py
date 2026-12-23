class Solution:
    def removeElement(self, nums: list[int], val: int) -> int:
        # Two pointers moving the same way: `read` visits every element, `write` is where the
        # next kept element goes. Everything before `write` is the answer so far.
        write = 0
        for read in range(len(nums)):
            if nums[read] != val:
                # Keep it. write <= read always, so this never overwrites an unread element.
                nums[write] = nums[read]
                write += 1
            # An element equal to val is skipped: write stays put and the next kept element
            # will be copied over it.
        return write  # the number of kept elements, which fill nums[:write]
