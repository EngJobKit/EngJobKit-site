class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def reverseKGroup(self, head: ListNode | None, k: int) -> ListNode | None:
        # A dummy node in front of head, so the first group has a node before it like every
        # other group, and dummy.next is always the current head.
        dummy = ListNode(0, head)
        before = dummy  # the node just before the next group to reverse

        while True:
            # Look exactly k nodes ahead (not to the end of the list: that would make the whole
            # thing O(n²/k)). kth is the group's last node, or None if fewer than k are left.
            kth = before
            for _ in range(k):
                kth = kth.next
                if kth is None:
                    return dummy.next  # a short last group stays as it is
            after = kth.next  # the first node after the group

            # Reverse the k nodes, as in Reverse Linked List. prev starts at `after`, not None,
            # so the group's first node, which becomes its last, ends up pointing at the rest
            # of the list: the right-hand stitch comes for free.
            first = before.next  # remember it: it's the group's tail after reversal
            prev, cur = after, first
            while cur is not after:
                nxt = cur.next
                cur.next = prev
                prev, cur = cur, nxt

            # The left-hand stitch: the node before the group now leads to its new first node.
            before.next = kth
            before = first  # the reversed group's tail is the node before the next group
