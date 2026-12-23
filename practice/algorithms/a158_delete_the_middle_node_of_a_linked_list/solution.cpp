#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    ListNode* deleteMiddle(ListNode* head) {
        // slow starts one node behind, on a dummy in front of head, so it stops on the node
        // before the middle. The dummy also handles a one-node list.
        ListNode dummy(0, head);
        ListNode *slow = &dummy, *fast = head;

        // fast takes two steps per round, slow one: when fast can't take two more, slow is on
        // index n / 2 - 1, just before the middle.
        while (fast && fast->next) {
            slow = slow->next;
            fast = fast->next->next;
        }

        // Unlink the middle. Whether to delete it depends on who owns the nodes; here the test
        // harness built them, so leave the memory alone.
        slow->next = slow->next->next;
        return dummy.next;  // not head: a one-node list loses its head
    }
};
