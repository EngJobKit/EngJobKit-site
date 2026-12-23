class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def isPalindrome(self, head: ListNode | None) -> bool:
        if head is None:  # an empty list reads the same both ways
            return True

        # Step 1: find the last node of the first half. With an odd length the middle node
        # ends the first half, so the second half is never the longer one.
        first_end = self.end_of_first_half(head)

        # Step 2: reverse the second half in place. Reading it from its new head now gives
        # the original list's values from the tail backwards.
        second = self.reverse(first_end.next)

        # Step 3: compare the first half with the reversed second half, one pair per step.
        # Stop at the end of the second half: an odd middle node is never compared.
        result = True
        a, b = head, second
        while b:
            if a.val != b.val:
                result = False
                break
            a, b = a.next, b.next

        # Step 4: put the list back as we found it before returning.
        first_end.next = self.reverse(second)
        return result

    def end_of_first_half(self, head: ListNode) -> ListNode:
        # slow moves 1 step, fast 2. When fast can't take two more, slow ends the first half:
        # the middle for an odd length, the first of the two central nodes for an even one.
        slow = fast = head
        while fast.next and fast.next.next:
            slow = slow.next
            fast = fast.next.next
        return slow

    def reverse(self, node: ListNode | None) -> ListNode | None:
        prev = None
        while node:
            nxt = node.next  # save the rest before overwriting the pointer
            node.next = prev
            prev, node = node, nxt
        return prev  # the old tail is the new head
