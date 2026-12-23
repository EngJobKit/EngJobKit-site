import java.util.*;

class Solution {
    public ListNode partition(ListNode head, int x) {
        // Two lists built from the existing nodes: values below x, and the rest. The dummy
        // nodes make appending uniform, even while a list is empty.
        ListNode beforeDummy = new ListNode(), afterDummy = new ListNode();
        ListNode beforeTail = beforeDummy, afterTail = afterDummy;

        for (ListNode node = head; node != null; node = node.next) {
            // Appending in visiting order keeps each group in its original order.
            if (node.val < x) {
                beforeTail.next = node;
                beforeTail = node;
            } else {
                afterTail.next = node;
                afterTail = node;
            }
        }

        afterTail.next = null; // it may still point at a node that went to `before`: no cycle
        beforeTail.next = afterDummy.next; // the small values, then the rest
        return beforeDummy.next;
    }
}
