MOD = 10**9 + 7


class Solution:
    def numTilings(self, n: int) -> int:
        # Build the tiling from left to right. The uncovered part of the board then always starts
        # with either a straight edge or one cell sticking out, so two counts describe every
        # state:
        #   full[k] = ways to cover exactly the first k columns
        #   part[k] = ways to cover the first k columns plus the top cell of column k
        # The version with the bottom cell sticking out is the mirror image: same count.
        full = [0] * (n + 1)
        part = [0] * (n + 1)
        full[0] = 1  # the empty board: one way, place nothing
        full[1] = 1  # one upright domino
        part[1] = 1  # a tromino covering column 0 and the top of column 1
        # part[0] = 0: a single cell can't be covered on its own.

        for k in range(2, n + 1):
            # The tile covering the last column of a full board is
            #   an upright domino            -> the rest is full[k - 1]
            #   two flat dominoes            -> the rest is full[k - 2]
            #   a tromino filling the notch  -> the rest is part[k - 2], top or bottom notch
            full[k] = (full[k - 1] + full[k - 2] + 2 * part[k - 2]) % MOD
            # The cell sticking out (top of column k) is covered by
            #   a tromino with column k - 1           -> the rest is full[k - 1]
            #   a flat domino with the top of k - 1   -> the rest is part[k - 1] (bottom notch)
            part[k] = (full[k - 1] + part[k - 1]) % MOD

        return full[n]
