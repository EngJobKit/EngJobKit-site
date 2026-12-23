class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def sortList(self, head: ListNode | None) -> ListNode | None:
        # Top-down merge sort. A list of zero or one node is already sorted.
        if head is None or head.next is None:
            return head

        # Split: find the end of the first half and cut there, so each half ends in None.
        middle = self.end_of_first_half(head)
        second = middle.next
        middle.next = None

        # Sort each half (the recursion is only log n deep: the halves shrink by half each
        # time), then merge the two sorted halves into one.
        return self.merge(self.sortList(head), self.sortList(second))

    def end_of_first_half(self, head: ListNode) -> ListNode:
        # slow moves 1 step, fast 2. When fast can't take two more, slow ends the first half.
        # Stopping on the left middle matters: for two nodes it leaves one in each half,
        # where the right middle would leave both in the first half and recurse forever.
        slow = fast = head
        while fast.next and fast.next.next:
            slow = slow.next
            fast = fast.next.next
        return slow

    def merge(self, a: ListNode | None, b: ListNode | None) -> ListNode | None:
        # Merge two sorted lists by relinking their nodes. The dummy node saves a special
        # case for the first node; `tail` is the last node of the merged part.
        dummy = tail = ListNode()
        while a and b:
            if a.val <= b.val:  # <= takes from `a` on ties, which keeps the sort stable
                tail.next, a = a, a.next
            else:
                tail.next, b = b, b.next
            tail = tail.next
        tail.next = a or b  # one list ran out: the rest of the other is already sorted
        return dummy.next
