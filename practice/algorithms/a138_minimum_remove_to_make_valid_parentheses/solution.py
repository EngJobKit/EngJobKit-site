class Solution:
    def minRemoveToMakeValid(self, s: str) -> str:
        # Match parentheses as in Valid Parentheses, but keep the indices of the open "(" on a
        # stack. Two kinds of parenthesis can't be matched, and only those are removed:
        #   - a ")" that arrives when nothing is open,
        #   - a "(" that is still open when the string ends.
        chars = list(s)
        open_at: list[int] = []  # indices of the "(" not matched yet
        for i, c in enumerate(chars):
            if c == "(":
                open_at.append(i)
            elif c == ")":
                if open_at:
                    open_at.pop()  # this ")" closes the most recent open "("
                else:
                    chars[i] = ""  # nothing to close: this ")" can never be matched
        for i in open_at:
            chars[i] = ""  # these "(" were never closed
        # One join builds the answer. Deleting each character from a list or string instead
        # would shift everything after it: O(n) per removal.
        return "".join(chars)
