class Solution:
    def romanToInt(self, s: str) -> int:
        # The value of each symbol: a dict lookup is O(1).
        value = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100, "D": 500, "M": 1000}

        total = 0
        for i, ch in enumerate(s):
            v = value[ch]
            # In a valid numeral the values never increase from left to right, except in the six
            # subtractive pairs (IV, IX, XL, XC, CD, CM), where a smaller symbol comes right before
            # a larger one. That smaller symbol counts negative: IX = -1 + 10 = 9.
            # The bounds check comes first, so the last symbol never looks past the end.
            if i + 1 < len(s) and v < value[s[i + 1]]:
                total -= v
            else:
                total += v  # the last symbol is always added: nothing follows it
        return total
