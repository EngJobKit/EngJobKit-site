class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def oddEvenList(self, head: ListNode | None) -> ListNode | None:
        # An empty list has nothing to regroup (and head.next would fail on None).
        if head is None:
            return None

        # Unzip the list into two lists in place. `odd` is the tail of the odd-position list,
        # `even` the tail of the even-position list. Keep the first even node: the odd list's
        # last node will point at it at the end.
        odd, even = head, head.next
        even_head = even

        # The two kinds of node alternate, so each tail's next node is found one past the
        # other tail. `even` is always the later of the two, so it decides when we stop.
        while even and even.next:
            odd.next = even.next  # the next odd node is the one after `even`
            odd = odd.next
            even.next = odd.next  # the next even node is the one after the new `odd`
            even = even.next

        # Join: odd positions, then even ones. The even list already ends in None: its last
        # node is the original tail, or `even.next = odd.next` set it to None when `odd` was
        # the original tail.
        odd.next = even_head
        return head
