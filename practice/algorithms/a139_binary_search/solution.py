class Solution:
    def search(self, nums: list[int], target: int) -> int:
        # Binary search over the closed range [lo, hi]. The promise kept on every step: if target
        # is in nums, its index is inside [lo, hi]. It starts as the whole list.
        lo, hi = 0, len(nums) - 1
        while lo <= hi:  # lo == hi still leaves one candidate to check
            mid = (lo + hi) // 2  # rounds down; Python ints never overflow
            if nums[mid] == target:
                return mid
            if nums[mid] < target:
                # nums is sorted, so nums[lo..mid] are all smaller than target: discard them.
                lo = mid + 1
            else:
                # nums[mid..hi] are all larger than target: discard them.
                hi = mid - 1
        return -1  # the range is empty: target isn't in nums
