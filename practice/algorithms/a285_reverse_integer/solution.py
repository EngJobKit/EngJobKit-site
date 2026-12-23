INT_MAX = 2**31 - 1  # 2,147,483,647: the largest 32-bit signed integer


class Solution:
    def reverse(self, x: int) -> int:
        # Pop digits off the end of |x| and push them onto rev; put the sign back at the end.
        # Python's // and % round toward minus infinity (-563 % 10 is 7), so working on the
        # magnitude keeps the digits simple. abs(-2**31) is 2**31, one past INT_MAX: Python
        # doesn't mind, but in Java and C++ it overflows, so those versions keep the sign on
        # every digit instead.
        sign = -1 if x < 0 else 1
        x = abs(x)
        rev = 0
        while x:
            x, digit = divmod(x, 10)  # pop: the last digit, and x without it
            # The push is rev * 10 + digit. Under the 32-bit rule we may not compute it when it
            # would overflow, so test first using values that fit: it overflows exactly when rev
            # is already above INT_MAX // 10 = 214,748,364, or equal to it with a digit above
            # INT_MAX % 10 = 7.
            if rev > INT_MAX // 10 or (rev == INT_MAX // 10 and digit > INT_MAX % 10):
                return 0
            rev = rev * 10 + digit
        # A negative result may reach -2**31, one further than -INT_MAX, but no input reverses to
        # exactly 2**31 (that would take x = -8,463,847,412), so one bound serves both signs.
        return sign * rev
