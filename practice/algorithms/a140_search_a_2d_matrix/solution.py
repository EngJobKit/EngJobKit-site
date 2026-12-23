class Solution:
    def searchMatrix(self, matrix: list[list[int]], target: int) -> bool:
        # Read row by row, the grid is one sorted list of rows * cols values: each row is sorted
        # and starts above where the previous row ended. Binary search that list by position,
        # without building it: position k is in row k // cols, column k % cols.
        rows, cols = len(matrix), len(matrix[0])

        # Closed range [lo, hi] of positions. The promise: if target is in the grid, its position
        # is inside [lo, hi].
        lo, hi = 0, rows * cols - 1
        while lo <= hi:
            mid = (lo + hi) // 2
            # Divide by the row length (cols), not by the number of rows.
            value = matrix[mid // cols][mid % cols]
            if value == target:
                return True
            if value < target:
                lo = mid + 1  # every position up to mid holds a smaller value
            else:
                hi = mid - 1  # every position from mid on holds a larger value
        return False  # the range is empty: target isn't in the grid
