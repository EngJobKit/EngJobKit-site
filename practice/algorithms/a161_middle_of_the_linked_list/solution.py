class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def middleNode(self, head: ListNode | None) -> ListNode | None:
        # slow moves one node per step and fast two, both starting at the head. After k steps
        # slow is at index k and fast at index 2k, so slow is always halfway to fast.
        slow = fast = head

        # Keep going while fast can take two more steps. The loop stops with fast on the last
        # node (odd length) or just past it (even length), so slow is at index n // 2: the
        # middle, or the second of the two central nodes.
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

        return slow
