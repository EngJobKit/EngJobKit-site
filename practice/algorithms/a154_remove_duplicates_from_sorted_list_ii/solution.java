import java.util.*;

class Solution {
    public ListNode deleteDuplicates(ListNode head) {
        // Sorted, so equal values form runs; a node survives only if its run has length 1.
        ListNode dummy = new ListNode(0, head); // the head itself may be deleted
        ListNode tail = dummy;                  // the last node known to survive
        ListNode cur = head;

        while (cur != null) {
            if (cur.next != null && cur.next.val == cur.val) {
                // A run of two or more: skip it all, then unlink it. tail stays put, because
                // cur may start another run of duplicates.
                int val = cur.val;
                while (cur != null && cur.val == val) cur = cur.next;
                tail.next = cur;
            } else {
                tail = cur; // appears exactly once: keep it
                cur = cur.next;
            }
        }
        return dummy.next;
    }
}
