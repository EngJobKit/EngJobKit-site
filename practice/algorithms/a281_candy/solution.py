class Solution:
    def candy(self, ratings: list[int]) -> int:
        n = len(ratings)
        # Left-to-right pass: the fewest candies that satisfy the rule for LEFT neighbors
        # alone. On a rising run each child needs one more than the child before; anywhere
        # else, 1 is enough. So candies[i] ends up as the length of the rising run ending at i.
        candies = [1] * n
        for i in range(1, n):
            if ratings[i] > ratings[i - 1]:
                candies[i] = candies[i - 1] + 1
        # Right-to-left pass for RIGHT neighbors. The right-only count would be
        # right[i] = right[i + 1] + 1 on a falling run, and each child needs at least the
        # larger of the two counts. We keep the right count in a variable and take the max in
        # place, so candies[i] becomes max(left[i], right[i]).
        right = 1
        total = candies[n - 1]
        for i in range(n - 2, -1, -1):
            right = right + 1 if ratings[i] > ratings[i + 1] else 1
            candies[i] = max(candies[i], right)
            total += candies[i]
        return total
