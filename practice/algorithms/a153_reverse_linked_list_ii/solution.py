class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def reverseBetween(self, head: ListNode | None, left: int, right: int) -> ListNode | None:
        # A dummy node in front of head, so that even when left = 1 the stretch has a node
        # before it, and dummy.next is the head whether or not the head changed.
        dummy = ListNode(0, head)

        # Walk to the node just before position left. The dummy is position 0, so that takes
        # left - 1 steps.
        before = dummy
        for _ in range(left - 1):
            before = before.next

        # Reverse the right - left + 1 nodes of the stretch, exactly as in Reverse Linked List.
        first = before.next  # the stretch's first node: it will be its last
        prev, cur = None, first
        for _ in range(right - left + 1):
            nxt = cur.next  # save the rest before overwriting the pointer
            cur.next = prev
            prev, cur = cur, nxt

        # Now prev is the stretch's new first node (the node that was at position right) and
        # cur is the first node after the stretch. Stitch both ends back into the list.
        before.next = prev
        first.next = cur
        return dummy.next
