class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        # Boyer-Moore voting. Picture each element cancelling out one element with a different
        # value. The majority value has more copies than all other values together, so it can't
        # be cancelled completely: it's the value left standing at the end.
        candidate = nums[0]
        count = 0  # copies of candidate not yet cancelled
        for x in nums:
            if count == 0:
                # Everything so far cancelled out in pairs: start over with x.
                candidate = x
            if x == candidate:
                count += 1
            else:
                count -= 1  # x and one copy of candidate cancel each other
        # The problem promises a majority exists. Without that promise, count the candidate's
        # copies in a second pass to confirm it.
        return candidate
