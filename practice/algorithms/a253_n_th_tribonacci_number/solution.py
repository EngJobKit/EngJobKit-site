class Solution:
    def tribonacci(self, n: int) -> int:
        # T(k) = T(k - 1) + T(k - 2) + T(k - 3), starting from T(0) = 0, T(1) = 1, T(2) = 1.
        # Filling the values from the start, each one needs only the previous three, so three
        # variables replace the whole table: O(n) time, O(1) space.
        if n == 0:
            return 0
        a, b, c = 0, 1, 1  # T(k - 3), T(k - 2), T(k - 1), starting with T(0), T(1), T(2)
        for _ in range(3, n + 1):
            # All three right-hand values are read before any name changes.
            a, b, c = b, c, a + b + c
        return c  # T(n); for n = 1 or 2 the loop never runs and c = 1 is the answer
