class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def deleteMiddle(self, head: ListNode | None) -> ListNode | None:
        # To unlink the middle we need the node just before it. Starting `slow` one node
        # behind, on a dummy node in front of the head, makes it stop there instead of on the
        # middle itself. The dummy also covers a one-node list, whose only node is the middle.
        dummy = ListNode(0, head)
        slow, fast = dummy, head

        # fast moves two nodes per step and slow one. Each step adds one node to the gap
        # between them, so when fast can't take two more steps, slow has walked half the
        # length: it is on the node at index floor(n / 2) - 1, the one before the middle.
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

        slow.next = slow.next.next  # skip over the middle node
        # dummy.next, not head: with one node, the head itself was deleted.
        return dummy.next
