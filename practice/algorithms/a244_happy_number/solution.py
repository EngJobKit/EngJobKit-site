class Solution:
    def isHappy(self, n: int) -> bool:
        # The numbers form a chain, like a linked list: each one points to the next, the sum of
        # the squares of its digits. The chain either reaches 1, which points to itself, or
        # falls into a loop that avoids 1. Floyd's fast and slow pointers tell which, with no
        # set of seen numbers: once both are on the loop, the fast one gains one step per round
        # and must land on the slow one.
        slow, fast = n, self.next_number(n)
        while fast != 1 and slow != fast:
            slow = self.next_number(slow)  # one step
            fast = self.next_number(self.next_number(fast))  # two steps
        # Either fast reached 1 (happy), or the pointers met on a loop without 1. A loop that
        # contains 1 is just 1 itself, and fast would have stopped there.
        return fast == 1

    def next_number(self, x: int) -> int:
        """The sum of the squares of x's digits."""
        total = 0
        while x:
            x, digit = divmod(x, 10)  # peel off the last digit
            total += digit * digit
        return total
