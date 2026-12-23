class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def mergeTwoLists(self, list1: ListNode | None, list2: ListNode | None) -> ListNode | None:
        # A dummy node in front of the output, so appending the first node is the same as
        # appending any other: tail.next = node, tail = node. The answer is dummy.next.
        dummy = tail = ListNode()

        # list1 and list2 always point at the smallest node not yet merged in each list. The
        # next node of the output is the smaller of the two.
        while list1 and list2:
            if list1.val <= list2.val:  # <= takes list1's node first on a tie (a stable merge)
                tail.next = list1
                list1 = list1.next
            else:
                tail.next = list2
                list2 = list2.next
            tail = tail.next

        # One list has run out. The other's remaining nodes are sorted and no smaller than
        # anything merged so far, so attach them all at once.
        tail.next = list1 or list2
        return dummy.next
