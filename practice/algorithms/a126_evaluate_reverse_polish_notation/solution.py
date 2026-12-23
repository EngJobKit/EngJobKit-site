class Solution:
    def evalRPN(self, tokens: list[str]) -> int:
        # Values that are waiting for an operator. An operator always takes the two most recent
        # ones, so they live on a stack.
        stack: list[int] = []
        for token in tokens:
            # Compare with the operator strings themselves: "-6" starts with "-" but is a number.
            if token not in ("+", "-", "*", "/"):
                stack.append(int(token))
                continue
            # The top of the stack is the RIGHT operand: in "7 2 -" it is the 2, pushed last.
            b = stack.pop()
            a = stack.pop()
            if token == "+":
                stack.append(a + b)
            elif token == "-":
                stack.append(a - b)
            elif token == "*":
                stack.append(a * b)
            else:
                # Python's // rounds down: -17 // 5 is -4. The problem truncates toward zero
                # (-3), so divide the sizes and give the quotient a minus sign when exactly one
                # of a and b is negative.
                quotient = abs(a) // abs(b)
                stack.append(quotient if (a < 0) == (b < 0) else -quotient)
        # A valid expression leaves exactly one value: the result.
        return stack[0]
