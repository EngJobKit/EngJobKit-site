class Solution:
    def multiply(self, num1: str, num2: str) -> str:
        # Long multiplication on the digits, never converting a whole string to a number.
        # The product of an m-digit and an n-digit number has at most m + n digits, so it fits in
        # m + n slots. Slot k (from the left) is worth 10^(m + n - 1 - k).
        m, n = len(num1), len(num2)
        slots = [0] * (m + n)

        # Digit i of num1 is worth 10^(m-1-i) and digit j of num2 is worth 10^(n-1-j), so their
        # product is worth 10^(m+n-2-i-j): it belongs in slot i + j + 1. A slot can collect many
        # products (at most 200 * 81 here), and the carrying happens afterwards.
        for i in range(m):
            a = ord(num1[i]) - ord("0")  # one character to one digit
            for j in range(n):
                slots[i + j + 1] += a * (ord(num2[j]) - ord("0"))

        # Carry from right to left, leaving one digit in each slot. The product is below
        # 10^(m + n), so nothing is left to carry past slot 0.
        carry = 0
        for k in range(m + n - 1, -1, -1):
            carry, slots[k] = divmod(slots[k] + carry, 10)

        # Leading zeros: slot 0 is 0 whenever the product has m + n - 1 digits (99 * 9 = 891),
        # and every slot is 0 when a factor is "0". Skip them, but keep the last slot so that a
        # zero product is "0", not "".
        start = 0
        while start < m + n - 1 and slots[start] == 0:
            start += 1
        return "".join(str(d) for d in slots[start:])
