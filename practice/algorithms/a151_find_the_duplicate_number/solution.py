class Solution:
    def findDuplicate(self, nums: list[int]) -> int:
        # Read the array as a linked list: index i links to index nums[i]. Every value is in
        # 1..n, so every link lands inside the array (which has n + 1 slots), and no value is 0,
        # so no link leads to index 0: it is the head of the list. Walking from 0 can't go on
        # forever without repeating, so the walk runs into a cycle. The node where it enters
        # the cycle has two links pointing to it, from two different indices: that node's
        # number is the value stored twice.

        # Phase 1 (Floyd): slow follows one link per step, fast two. Once both are in the cycle,
        # fast gains one node per step on slow, so they must meet somewhere inside it.
        slow = fast = 0
        while True:
            slow = nums[slow]
            fast = nums[nums[fast]]
            if slow == fast:
                break

        # Phase 2: the distance from index 0 to the cycle's entrance equals the distance from
        # the meeting point forward to the entrance (going round the cycle). So restart one
        # pointer at 0, move both one link per step, and they meet exactly at the entrance.
        slow = 0
        while slow != fast:
            slow = nums[slow]
            fast = nums[fast]
        return slow
