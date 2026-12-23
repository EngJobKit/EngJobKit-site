class Solution:
    def calculate(self, s: str) -> int:
        # * and / bind tighter than + and -, so the expression is a sum of terms, and each term
        # is a run of numbers joined by * and /. Scan once, keeping:
        total = 0  # the sum of the terms already finished
        term = 0  # the term still open: * and / may change it, + and - finish it
        num = 0  # the number being read, digit by digit
        op = "+"  # the operator before num; the first number behaves as if "+" came first
        # The "+" added at the end finishes the last number and the last term, like any operator.
        for c in s + "+":
            if c.isdigit():
                num = num * 10 + int(c)
            elif c in "+-*/":
                # num is complete: apply the operator that came BEFORE it.
                if op == "+" or op == "-":
                    total += term  # the open term is finished
                    term = num if op == "+" else -num  # num starts the next one, with its sign
                elif op == "*":
                    term *= num
                else:
                    # Division must drop the fraction (round toward zero), but // rounds down:
                    # -9 // 2 is -5, not -4. So divide the absolute value and restore the sign.
                    quotient = abs(term) // num
                    term = quotient if term >= 0 else -quotient
                op, num = c, 0
            # Spaces fall through: they change nothing.
        return total + term  # the "+" at the end added every term but the last
