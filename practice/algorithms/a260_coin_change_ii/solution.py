class Solution:
    def change(self, amount: int, coins: list[int]) -> int:
        # ways[a] = the number of combinations, using only the coins seen so far, that add up
        # to exactly a. With no coins yet, the only amount we can make is 0, in one way: the
        # empty combination.
        ways = [1] + [0] * amount

        # Coins in the OUTER loop: every combination is built in one fixed order, first all of
        # its coins[0]s, then its coins[1]s, and so on. While coin c is being added, the table
        # only holds combinations of earlier coins, so 2 + 1 and 1 + 2 are never counted twice.
        for c in coins:
            # Amounts upwards: ways[a - c] has already been updated for c, so it may already
            # contain some c's, and adding one more lets each coin be used any number of times.
            for a in range(c, amount + 1):
                ways[a] += ways[a - c]  # combinations that use at least one more c

        return ways[amount]
