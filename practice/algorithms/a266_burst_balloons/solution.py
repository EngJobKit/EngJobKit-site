class Solution:
    def maxCoins(self, nums: list[int]) -> int:
        # Pad the row with a 1 at each end: a missing neighbor counts as 1, and the padding
        # balloons are never burst, so every real balloon always has two neighbors.
        vals = [1, *nums, 1]
        n = len(vals)

        # best[left][right] = the most coins from bursting every balloon strictly between
        # positions left and right, while those two are still there. Adjacent positions have
        # nothing between them, so the table starts at 0.
        best = [[0] * n for _ in range(n)]

        # The trick is to choose the balloon k that bursts LAST between left and right. Until
        # then k stands as a wall, so the balloons on its left only ever touch left, k and each
        # other, and the same on its right: two independent, smaller problems. When k finally
        # bursts, its neighbors are left and right.
        #
        # Both halves are shorter intervals, so fill the table by gap = right - left, shortest
        # first. Each cell tries every k in between: O(n^3) in all.
        for gap in range(2, n):
            for left in range(n - gap):
                right = left + gap
                ends = vals[left] * vals[right]  # the same for every choice of k
                row = best[left]
                most = 0
                for k in range(left + 1, right):
                    coins = row[k] + best[k][right] + ends * vals[k]
                    if coins > most:
                        most = coins
                row[right] = most

        # The whole row lies between the two padding balloons.
        return best[0][n - 1]
