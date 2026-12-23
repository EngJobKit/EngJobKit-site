class Solution:
    # The seven symbols plus the six subtractive pairs, from largest to smallest. Treating each
    # pair as a symbol of its own means the greedy loop never has to think about subtraction.
    VALUES = (
        (1000, "M"),
        (900, "CM"),
        (500, "D"),
        (400, "CD"),
        (100, "C"),
        (90, "XC"),
        (50, "L"),
        (40, "XL"),
        (10, "X"),
        (9, "IX"),
        (5, "V"),
        (4, "IV"),
        (1, "I"),
    )

    def intToRoman(self, num: int) -> str:
        parts = []  # pieces of the answer, joined once at the end
        for value, symbol in self.VALUES:
            # Greedy: write the largest value that still fits, as often as it fits. Only M, C, X
            # and I can fit more than once (at most three times); each pair fits at most once.
            while num >= value:
                parts.append(symbol)
                num -= value
        return "".join(parts)
