class Solution:
    def longestOnes(self, nums: list[int], k: int) -> int:
        # The longest run we can make is the longest window holding at most k zeros: change
        # every zero inside it.
        zeros = 0  # zeros in the window nums[left..right]
        left = best = 0
        for right, x in enumerate(nums):
            if x == 0:
                zeros += 1  # grow: nums[right] enters
            # Too many zeros: shrink from the left until the window is valid again. Every window
            # starting before left also contains this invalid one, so none of them can work.
            while zeros > k:
                if nums[left] == 0:
                    zeros -= 1
                left += 1
            best = max(best, right - left + 1)  # valid again: record it
        return best
