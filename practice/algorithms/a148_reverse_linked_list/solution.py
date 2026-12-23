class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def reverseList(self, head: ListNode | None) -> ListNode | None:
        # Two lists at every moment: prev is the head of the part already reversed (empty at
        # first), cur is the head of the part still to do. Each step moves one node from the
        # front of cur's list to the front of prev's.
        prev, cur = None, head
        while cur:
            nxt = cur.next  # save the rest of the list: the next line overwrites the pointer
            cur.next = prev  # flip this node's arrow to point backwards
            prev = cur  # the reversed part now starts at this node
            cur = nxt  # carry on with the rest
        # cur fell off the end, so prev is the old tail: the head of the reversed list.
        return prev
