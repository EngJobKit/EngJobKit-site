class Solution:
    def rotate(self, nums: list[int], k: int) -> None:
        n = len(nums)
        # Rotating by n changes nothing, so only k % n steps matter (k can be far larger than n).
        k %= n
        # Rotating right by k moves the last k elements, as a block, to the front:
        # [A | B] becomes [B | A], where B is the last k elements. Reversing the whole array
        # gives [B reversed | A reversed]: the blocks are in the right place but each is
        # backwards, so reverse each block again.
        self.reverse(nums, 0, n - 1)
        self.reverse(nums, 0, k - 1)
        self.reverse(nums, k, n - 1)

    def reverse(self, nums: list[int], lo: int, hi: int) -> None:
        """Reverse nums[lo..hi] in place with two pointers moving inwards (empty if lo >= hi)."""
        while lo < hi:
            nums[lo], nums[hi] = nums[hi], nums[lo]
            lo += 1
            hi -= 1
