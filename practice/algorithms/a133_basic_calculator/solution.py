class Solution:
    def calculate(self, s: str) -> int:
        # With only + and -, an expression is a sum of signed terms, and a parenthesized group
        # is one more term. On "(" we put the outer sum aside on a stack and start a fresh one;
        # on ")" we fold the group's value back into the sum we put aside.
        result = 0  # the sum of the terms finished so far, at the current level
        sign = 1  # the sign in front of the term being read: +1 or -1
        num = 0  # the number being read, digit by digit
        stack: list[int] = []  # at each "(": the outer result, then the sign before the group
        for c in s:
            if c.isdigit():
                num = num * 10 + int(c)  # a number can have several digits
            elif c == "+" or c == "-":
                result += sign * num  # the operator ends the number before it
                num = 0
                sign = 1 if c == "+" else -1
            elif c == "(":
                # Pause the outer sum. A unary minus needs nothing special: in "-(" the result
                # so far is 0 and the sign is -1, exactly as if it read "0 - (".
                stack.append(result)
                stack.append(sign)
                result, sign = 0, 1
            elif c == ")":
                result += sign * num  # finish the group's last term
                num = 0
                sign_before = stack.pop()
                result = stack.pop() + sign_before * result  # outer sum +/- the group's value
            # A space falls through: it separates tokens but changes nothing.
        return result + sign * num  # the last number has no operator after it to add it
