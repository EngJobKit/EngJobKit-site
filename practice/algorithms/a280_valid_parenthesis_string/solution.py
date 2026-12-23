class Solution:
    def checkValidString(self, s: str) -> bool:
        # Every choice of wildcards gives its own count of unmatched '(' after each prefix.
        # The set of possible counts is always a range with no gaps, so we keep its ends:
        #   lo: the smallest possible count (wildcards close whenever they can)
        #   hi: the largest possible count (every wildcard opens)
        lo = hi = 0
        for ch in s:
            if ch == "(":
                lo += 1
                hi += 1
            elif ch == ")":
                lo -= 1
                hi -= 1
            else:  # '*' can be ')', nothing, or '(': the range widens by one each way
                lo -= 1
                hi += 1
            if hi < 0:
                return False  # too many ')' even if every wildcard so far is '('
            # A count below 0 means a ')' closed nothing: those choices are dead, so the
            # range really starts at 0.
            lo = max(lo, 0)
        return lo == 0  # some choice leaves every '(' closed
