class MinStack:
    def __init__(self) -> None:
        # Each entry is a pair: a value, and the smallest value at or below it in the stack.
        # Only the top of a stack ever changes, so the values below an entry stay put for as
        # long as it's there, and its stored minimum stays right.
        self.stack: list[tuple[int, int]] = []

    def push(self, val: int) -> None:
        # The minimum of the stack with val on top: val itself, or the minimum below it,
        # which the current top already holds. An empty stack has nothing below.
        low = min(val, self.stack[-1][1]) if self.stack else val
        self.stack.append((val, low))

    def pop(self) -> None:
        # The entries below were pushed before this one, so their minimums never included it:
        # removing it leaves them all correct, and the new top holds the new minimum.
        self.stack.pop()

    def top(self) -> int:
        return self.stack[-1][0]

    def getMin(self) -> int:
        # The top entry's minimum covers everything at or below it: the whole stack.
        return self.stack[-1][1]
