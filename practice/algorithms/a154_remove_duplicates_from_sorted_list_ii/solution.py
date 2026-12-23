class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def deleteDuplicates(self, head: ListNode | None) -> ListNode | None:
        # The list is sorted, so equal values sit next to each other in runs. A node survives
        # exactly when its run has length 1.
        dummy = ListNode(0, head)  # the head itself may be deleted
        tail = dummy  # the last node known to survive (the dummy until we find one)
        cur = head  # the first node of the next run to look at

        while cur:
            if cur.next and cur.next.val == cur.val:
                # A run of two or more: skip past every node with this value...
                val = cur.val
                while cur and cur.val == val:
                    cur = cur.next
                # ...and unlink the whole run. cur may start another run of duplicates, so
                # tail doesn't move: the next round checks cur and fixes tail.next again.
                tail.next = cur
            else:
                # A run of one: this value appears exactly once, so keep the node.
                tail = cur
                cur = cur.next

        return dummy.next
