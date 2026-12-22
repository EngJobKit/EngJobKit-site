import java.util.*;

class Solution {
    public ListNode mergeKLists(ListNode[] lists) {
        // The heap holds the current head of every list that still has nodes, so at most k
        // entries and O(log k) per operation. The comparator looks only at the values. Equal
        // values need no tie-breaker: either node may come out first. (Integer.compare, not
        // a.val - b.val: a subtraction can overflow when the values are far apart.)
        PriorityQueue<ListNode> heap = new PriorityQueue<>((a, b) -> Integer.compare(a.val, b.val));
        for (ListNode node : lists) {
            if (node != null) heap.add(node); // skip empty lists
        }

        ListNode dummy = new ListNode(); // a placeholder in front of the output: no first-node case
        ListNode tail = dummy;
        while (!heap.isEmpty()) {
            ListNode node = heap.poll(); // the smallest node not merged yet
            tail.next = node; // relink the existing node instead of copying it
            tail = node;
            if (node.next != null) heap.add(node.next); // its list's next node is the new head
        }
        // The last node polled was the last of its list, so its next is already null.
        return dummy.next;
    }
}
