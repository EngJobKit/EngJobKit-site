class Solution:
    def longestValidParentheses(self, s: str) -> int:
        # A stack of indices, as in Valid Parentheses. At the bottom is a "wall": the index of the
        # last ")" that had no partner (-1 at the start), which no valid substring can cross.
        # Above it, the indices of the "(" still waiting for their ")".
        stack = [-1]
        best = 0
        for i, c in enumerate(s):
            if c == "(":
                stack.append(i)
            else:
                stack.pop()  # match this ")" with the "(" on top, or remove the wall
                if not stack:
                    # It was the wall: nothing was open, so this ")" has no partner and is
                    # the new wall.
                    stack.append(i)
                else:
                    # Everything after the new top, up to i, is matched: that is the longest
                    # valid substring ending at i.
                    best = max(best, i - stack[-1])
        return best
