class Solution:
    def containsNearbyDuplicate(self, nums: list[int], k: int) -> bool:
        # The values at the (up to) k indices just before i: the only ones close enough to pair
        # with nums[i]. A set answers "is x among them?" in O(1) on average.
        window: set[int] = set()
        for i, x in enumerate(nums):
            if x in window:
                return True  # an equal value at most k indices back
            window.add(x)
            # Slide: the value at i - k is too far from i + 1, the next index to be checked.
            # The window's values are all distinct (a repeat would have returned above), so this
            # removes exactly the value at index i - k. With k = 0 it removes x straight away.
            if i >= k:
                window.remove(nums[i - k])
        return False
