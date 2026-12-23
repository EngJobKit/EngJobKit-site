class Solution:
    def canPlaceFlowers(self, flowerbed: list[int], n: int) -> bool:
        # Greedy: walk left to right and plant in every plot that can take a flower. Planting as
        # early as possible never costs a flower later, so this plants the most flowers possible.
        planted = 0
        # Whether the plot to the left holds a flower, counting the ones we plant on the way.
        # Keeping it in a variable means the caller's list isn't changed.
        left_full = False  # the left edge of the bed counts as empty
        last = len(flowerbed) - 1
        for i, plot in enumerate(flowerbed):
            right_full = i < last and flowerbed[i + 1] == 1  # the right edge counts as empty
            if plot == 0 and not left_full and not right_full:
                planted += 1
                if planted >= n:
                    return True  # enough already: no need to look further
                left_full = True  # the flower we just planted is the next plot's left neighbor
            else:
                left_full = plot == 1
        # Reached when the walk ends short of n, or when n == 0 and nothing was planted.
        return planted >= n
