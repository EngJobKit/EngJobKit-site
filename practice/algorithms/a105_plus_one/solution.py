class Solution:
    def plusOne(self, digits: list[int]) -> list[int]:
        # Add 1 the way you would on paper: start at the last digit and carry to the left.
        # Only the trailing 9s change (to 0), plus the digit just before them (+1).
        # Like the usual answer, this changes digits in place and returns it; copy it first
        # (digits = digits[:]) if the caller still needs the original.
        for i in range(len(digits) - 1, -1, -1):
            if digits[i] < 9:
                digits[i] += 1  # no carry out of this digit: everything to its left stays
                return digits
            digits[i] = 0  # 9 + 1 = 10: write 0 and carry 1 into the next digit to the left
        # The loop only ends here when every digit was 9 (99...9 + 1 = 100...0): the number
        # gains a digit, a 1 followed by len(digits) zeros.
        return [1] + [0] * len(digits)
