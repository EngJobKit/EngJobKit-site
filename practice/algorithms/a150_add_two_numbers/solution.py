class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def addTwoNumbers(self, l1: ListNode | None, l2: ListNode | None) -> ListNode | None:
        # The heads hold the ones digits, so walking both lists from the front adds the numbers
        # column by column, right to left, exactly as on paper.
        dummy = tail = ListNode()  # a placeholder in front of the result: no first-digit case
        carry = 0

        # Keep going while either number has digits left, or a carry still has to be written:
        # 999 + 1 needs a fourth digit that neither list has.
        while l1 or l2 or carry:
            total = carry
            if l1:  # a list that has run out counts as a 0 in this column
                total += l1.val
                l1 = l1.next
            if l2:
                total += l2.val
                l2 = l2.next
            # total is at most 9 + 9 + 1 = 19: write its last digit, carry the rest (0 or 1).
            carry, digit = divmod(total, 10)
            tail.next = ListNode(digit)
            tail = tail.next

        return dummy.next
