class Solution:
    def generateParenthesis(self, n: int) -> list[str]:
        out: list[str] = []
        path: list[str] = []  # the string being built, one character per entry

        def backtrack(opened: int, closed: int) -> None:
            """Extend path, which holds `opened` "(" and `closed` ")", in every legal way."""
            if len(path) == 2 * n:
                out.append("".join(path))  # both counts are n: a balanced string
                return
            # "(" is legal while fewer than n are written: the string can still be finished.
            if opened < n:
                path.append("(")  # choose
                backtrack(opened + 1, closed)  # explore
                path.pop()  # un-choose, so the next branch starts from the same prefix
            # ")" is legal only while something is open: closed < opened, not closed < n.
            # Checking it here means no prefix ever goes negative, so there are no dead ends.
            if closed < opened:
                path.append(")")
                backtrack(opened, closed + 1)
                path.pop()

        # n = 0 records the empty string straight away: one balanced string with no pairs.
        backtrack(0, 0)
        return out
