class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def rotateRight(self, head: ListNode | None, k: int) -> ListNode | None:
        if head is None:
            return None  # nothing to rotate (and k % 0 below would raise)

        # One pass finds both the length and the last node.
        n, tail = 1, head
        while tail.next:
            tail = tail.next
            n += 1

        # Rotating by n puts every node back where it started, so only k mod n matters. This
        # is what makes k = 2 * 10^9 cheap.
        k %= n
        if k == 0:
            return head

        # Rotating right by k moves the last k nodes to the front, in order. The new tail is
        # the node just before them: node number n - k, which is n - k - 1 steps from head.
        new_tail = head
        for _ in range(n - k - 1):
            new_tail = new_tail.next
        new_head = new_tail.next

        # Relink: the old tail leads to the old head, and the new tail ends the list.
        tail.next = head
        new_tail.next = None
        return new_head
