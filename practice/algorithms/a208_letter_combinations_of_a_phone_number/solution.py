# The letters on each key, indexed by the digit itself. 0 and 1 carry no letters; keeping them
# as empty entries means KEYS[int(d)] needs no offset.
KEYS = ("", "", "abc", "def", "ghi", "jkl", "mno", "pqrs", "tuv", "wxyz")


class Solution:
    def letterCombinations(self, digits: str) -> list[str]:
        # No digits, no strings. Without this, the search below would record "" once.
        if not digits:
            return []
        out: list[str] = []
        path: list[str] = []  # the letters chosen so far, one per digit

        def backtrack(i: int) -> None:
            """Choose a letter for digits[i], then for every digit after it."""
            if i == len(digits):
                out.append("".join(path))  # one letter per digit: a finished string
                return
            # One call per digit stands in for one nested loop per digit, so the number of
            # digits doesn't have to be known when the code is written.
            for letter in KEYS[int(digits[i])]:
                path.append(letter)  # choose
                backtrack(i + 1)  # explore: the remaining digits
                path.pop()  # un-choose: the next letter of this key takes its place

        backtrack(0)
        return out
