class MyQueue:
    def __init__(self) -> None:
        # Two stacks. New values go on top of inbox. outbox holds older values with the oldest
        # on top, so the front of the queue is always outbox's top once outbox has anything.
        self.inbox: list[int] = []
        self.outbox: list[int] = []

    def push(self, x: int) -> None:
        self.inbox.append(x)

    def pop(self) -> int:
        self._refill()
        return self.outbox.pop()

    def peek(self) -> int:
        self._refill()
        return self.outbox[-1]

    def empty(self) -> bool:
        return not self.inbox and not self.outbox

    def _refill(self) -> None:
        # Pour only when outbox is empty. Everything in inbox is newer than everything in
        # outbox, so pouring earlier would bury older values under newer ones.
        if not self.outbox:
            # Pouring reverses the order: inbox's bottom, its oldest value, ends up on top.
            # Each value is poured at most once, which is what makes the calls O(1) amortized.
            while self.inbox:
                self.outbox.append(self.inbox.pop())
