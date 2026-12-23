import java.util.*;

class Solution {
    public ListNode deleteMiddle(ListNode head) {
        // slow starts one node behind, on a dummy in front of head, so it stops on the node
        // before the middle. The dummy also handles a one-node list.
        ListNode dummy = new ListNode(0, head);
        ListNode slow = dummy, fast = head;

        // fast takes two steps per round, slow one: when fast can't take two more, slow is on
        // index n / 2 - 1, just before the middle.
        while (fast != null && fast.next != null) {
            slow = slow.next;
            fast = fast.next.next;
        }

        slow.next = slow.next.next; // skip over the middle
        return dummy.next; // not head: a one-node list loses its head
    }
}
