class Solution:
    def nextGreaterElements(self, nums: list[int]) -> list[int]:
        n = len(nums)
        answer = [-1] * n  # positions that are never popped keep -1: nothing is greater
        # Positions still waiting for a greater number. Their values never increase from bottom to
        # top, because a new number first pops everything smaller than itself.
        waiting: list[int] = []
        # Two trips round the circle: the second lets the numbers at the start answer the
        # positions near the end.
        for i in range(2 * n):
            x = nums[i % n]
            while waiting and nums[waiting[-1]] < x:
                answer[waiting.pop()] = x  # x is the first greater number this position has met
            if i < n:
                waiting.append(i)  # each position waits once, so only the first trip pushes
        return answer
