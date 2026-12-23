class Solution:
    def myAtoi(self, s: str) -> int:
        INT_MAX, INT_MIN = 2**31 - 1, -(2**31)
        n = len(s)
        i = 0  # one index that only moves forward; check i < n before every read

        # Step 1: skip leading spaces (only " ", not tabs or newlines).
        while i < n and s[i] == " ":
            i += 1

        # Step 2: at most one sign.
        sign = 1
        if i < n and s[i] in "+-":
            if s[i] == "-":
                sign = -1
            i += 1

        # Step 3: digits. Compare with "0".."9": str.isdigit() also accepts other Unicode digits.
        result = 0  # the magnitude; the sign is applied at the end
        while i < n and "0" <= s[i] <= "9":
            d = ord(s[i]) - ord("0")
            # Would result * 10 + d pass INT_MAX? Python's ints can't overflow, but in Java or C++
            # this line would, so check before updating, using only values that fit in 32 bits.
            # A negative magnitude past INT_MAX is at least 2^31, so INT_MIN is the answer (exact
            # for 2^31, clamped beyond it).
            if result > (INT_MAX - d) // 10:
                return INT_MAX if sign == 1 else INT_MIN
            result = result * 10 + d
            i += 1

        # Step 4: with no digits, result is still 0. Step 5 (clamping) happened in the loop.
        return sign * result
