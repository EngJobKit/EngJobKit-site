import java.util.*;

class Solution {
    public ListNode addTwoNumbers(ListNode l1, ListNode l2) {
        // The heads hold the ones digits, so walking from the front adds column by column,
        // right to left, as on paper.
        ListNode dummy = new ListNode();
        ListNode tail = dummy;
        int carry = 0;

        // Continue while either number has digits left or a carry remains (999 + 1 = 1000).
        while (l1 != null || l2 != null || carry != 0) {
            int total = carry;
            if (l1 != null) { // a list that has run out counts as 0 in this column
                total += l1.val;
                l1 = l1.next;
            }
            if (l2 != null) {
                total += l2.val;
                l2 = l2.next;
            }
            // total is at most 9 + 9 + 1 = 19: write the last digit, carry the rest.
            carry = total / 10;
            tail.next = new ListNode(total % 10);
            tail = tail.next;
        }
        return dummy.next;
    }
}
