class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def partition(self, head: ListNode | None, x: int) -> ListNode | None:
        # Two new lists, built from the existing nodes: `before` collects the values below x,
        # `after` the rest. Each starts with a dummy node, so appending never has to ask
        # "is this list still empty?", and an empty group simply stays as its dummy.
        before_dummy = before_tail = ListNode()
        after_dummy = after_tail = ListNode()

        node = head
        while node:
            # Append the node to the end of its group. Nodes are appended in the order we
            # visit them, so each group keeps its original order.
            if node.val < x:
                before_tail.next = node
                before_tail = node
            else:
                after_tail.next = node
                after_tail = node
            node = node.next

        # The last node of `after` may still point at a node that went to `before`: cut it,
        # or the result loops forever.
        after_tail.next = None
        # Join the groups: the small values, then the rest. If `before` is empty,
        # before_tail is its dummy and this still works.
        before_tail.next = after_dummy.next
        return before_dummy.next
