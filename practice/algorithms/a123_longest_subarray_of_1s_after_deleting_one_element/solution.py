class Solution:
    def longestSubarray(self, nums: list[int]) -> int:
        # After the deletion, the run of 1s was a window of nums holding at most one 0 (the
        # deleted element), so the answer is the longest such window, minus 1.
        last_zero = -1  # index of the most recent 0, or -1 if none yet
        left = 0  # the window nums[left..right] holds at most one 0
        best = 0
        for right, x in enumerate(nums):
            if x == 0:
                # A second 0 would enter: the older one must leave, so the window starts just
                # after it. One jump replaces shrinking step by step.
                left = last_zero + 1
                last_zero = right
            # The window's length minus the deleted element (its 0, or any element if it has no
            # 0: one must go even when everything is a 1).
            best = max(best, right - left)
        return best
