class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def pairSum(self, head: ListNode | None) -> int:
        # Step 1: find the first node of the second half. fast moves two nodes per step and
        # slow one; the length is even, so when fast falls off the end, slow is on index n / 2.
        slow = fast = head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

        # Step 2: reverse the second half in place. Its last node becomes its first, so
        # walking it now visits the twins of the first half's nodes in order.
        second = self.reverse(slow)

        # Step 3: walk both halves together. The node at index i in the first half meets the
        # node at index n - 1 - i: its twin.
        best = 0
        a, b = head, second
        while b:
            best = max(best, a.val + b.val)
            a, b = a.next, b.next

        # Leave the input as we found it: reversing again restores the second half, and the
        # first half's last node never stopped pointing at node n / 2.
        self.reverse(second)
        return best

    def reverse(self, node: ListNode | None) -> ListNode | None:
        prev = None
        while node:
            nxt = node.next  # save the rest before overwriting the pointer
            node.next = prev
            prev, node = node, nxt
        return prev  # the old tail is the new head
