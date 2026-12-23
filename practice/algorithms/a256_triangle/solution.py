class Solution:
    def minimumTotal(self, triangle: list[list[int]]) -> int:
        # best(i, j) = the cheapest path from position (i, j) down to the bottom row. From (i, j)
        # the path continues at (i + 1, j) or (i + 1, j + 1), so
        #   best(i, j) = triangle[i][j] + min(best(i + 1, j), best(i + 1, j + 1)),
        # and on the bottom row best is the number itself. The answer is best(0, 0).
        #
        # Working from the bottom row up, each row of best reads only the row below it, so one
        # list holds it. Copy the bottom row rather than aliasing it, so the input is untouched.
        best = list(triangle[-1])
        for i in range(len(triangle) - 2, -1, -1):
            row = triangle[i]
            for j in range(i + 1):
                # best[j] and best[j + 1] still hold row i + 1. Going left to right is safe:
                # writing best[j] never destroys a value that a later j in this row reads.
                best[j] = row[j] + min(best[j], best[j + 1])
        return best[0]
