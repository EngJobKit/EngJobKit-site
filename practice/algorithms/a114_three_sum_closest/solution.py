class Solution:
    def threeSumClosest(self, nums: list[int], target: int) -> int:
        # The 3Sum walk: sort, fix the first number, and search the rest with two pointers. Each
        # move discards totals that can't be closer than the one just checked.
        nums = sorted(nums)  # a sorted copy: the caller's list is left alone
        n = len(nums)
        best = nums[0] + nums[1] + nums[2]  # a real sum to start from, not a sentinel

        for i in range(n - 2):
            lo, hi = i + 1, n - 1
            while lo < hi:
                total = nums[i] + nums[lo] + nums[hi]
                if abs(total - target) < abs(best - target):
                    best = total
                if total < target:
                    # Every other partner of nums[lo] is no larger than nums[hi], so those totals
                    # are even further below the target: nums[lo] is done for this i.
                    lo += 1
                elif total > target:
                    hi -= 1  # the mirror image: nums[hi] is done for this i
                else:
                    return total  # exactly on target: nothing can be closer

        return best
