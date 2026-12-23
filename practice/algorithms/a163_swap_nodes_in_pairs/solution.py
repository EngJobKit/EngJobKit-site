class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def swapPairs(self, head: ListNode | None) -> ListNode | None:
        # A dummy node in front of the head means every pair has a node before it, including
        # the first pair, whose swap changes the head.
        dummy = ListNode(0, head)
        prev = dummy  # the node just before the next pair to swap

        # Swap while at least two nodes remain. An odd node out at the end stays put.
        while prev.next and prev.next.next:
            first = prev.next
            second = first.next

            # Three links change, in this order, so nothing is lost:
            first.next = second.next  # first now points past the pair, to the rest
            second.next = first  # second points back to first
            prev.next = second  # the node before the pair now leads into second

            # first is now the pair's second node, so it sits just before the next pair.
            prev = first

        # Not `head`: the old head is now the second node.
        return dummy.next
