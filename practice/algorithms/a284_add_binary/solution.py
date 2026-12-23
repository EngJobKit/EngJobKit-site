class Solution:
    def addBinary(self, a: str, b: str) -> str:
        # Column addition, as on paper, from the rightmost (lowest) digit of each string.
        i, j = len(a) - 1, len(b) - 1
        carry = 0
        digits = []  # the sum's digits, lowest first; reversed once at the end
        # Keep going while either number has digits left, or a carry is still waiting to be
        # written: "1" + "1" ends with both strings used up and a carry of 1.
        while i >= 0 or j >= 0 or carry:
            total = carry  # 0 to 3: two digits plus the carry
            if i >= 0:
                total += int(a[i])
                i -= 1
            if j >= 0:  # a string that has run out counts as a 0 digit
                total += int(b[j])
                j -= 1
            digits.append(str(total % 2))  # the digit written in this column
            carry = total // 2  # 2 or 3 carries 1 into the next column
        # Appending and reversing once is O(n). Building the string with digit + result
        # would copy the whole string on every step: O(n^2).
        return "".join(reversed(digits))
