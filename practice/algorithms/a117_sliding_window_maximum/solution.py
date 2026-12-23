from collections import deque


class Solution:
    def maxSlidingWindow(self, nums: list[int], k: int) -> list[int]:
        # Indices of the elements that could still be some window's maximum, oldest at the
        # front. Their values strictly decrease from front to back, so the front is the maximum.
        candidates: deque[int] = deque()
        result = []
        for i, x in enumerate(nums):
            # An older element <= x can never be a maximum again: x is at least as large and
            # stays in the window longer. Drop those from the back before pushing i.
            while candidates and nums[candidates[-1]] <= x:
                candidates.pop()
            candidates.append(i)
            # The window is now nums[i - k + 1 .. i], so index i - k has just left it. If it is
            # still a candidate, it is the oldest one, at the front.
            if candidates[0] == i - k:
                candidates.popleft()
            # Record from the moment the first window is complete.
            if i >= k - 1:
                result.append(nums[candidates[0]])
        return result
