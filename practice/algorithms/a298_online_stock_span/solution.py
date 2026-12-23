class StockSpanner:
    def __init__(self) -> None:
        # Pairs (price, span) for the days that could still stop a later span. A day priced at
        # or below a later day can't: the later day, nearer and at least as high, stops the
        # span first. So the prices on the stack strictly fall from bottom to top.
        self.stack: list[tuple[int, int]] = []

    def next(self, price: int) -> int:
        span = 1  # today itself
        # Every day at or below today's price is inside today's span, and so is every day that
        # day had already absorbed into its own span. Pop it and add its span.
        while self.stack and self.stack[-1][0] <= price:
            span += self.stack.pop()[1]
        # The day now on top, if any, is the nearest higher price: the span stops there.
        self.stack.append((price, span))
        return span
