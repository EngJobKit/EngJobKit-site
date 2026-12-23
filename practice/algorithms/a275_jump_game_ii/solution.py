class Solution:
    def jump(self, nums: list[int]) -> int:
        # BFS by levels without a queue. The indices reachable in at most k jumps are always a
        # prefix of the array, so each BFS level is a window of neighboring indices.
        # end: the last index of the current window (reachable with `jumps` jumps).
        # farthest: the furthest index reachable with one more jump from anywhere seen so far.
        jumps = end = farthest = 0
        # Stop before the last index: once we stand there, no further jump is needed.
        for i in range(len(nums) - 1):
            farthest = max(farthest, i + nums[i])
            if i == end:
                # Every index in the current window has had its say, so one more jump takes
                # us anywhere up to farthest: that is the next window. (The input guarantees
                # farthest > i here, or the last index would be unreachable.)
                jumps += 1
                end = farthest
                if end >= len(nums) - 1:
                    break  # the new window already contains the last index
        return jumps
