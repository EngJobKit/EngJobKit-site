#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    ListNode* reverseKGroup(ListNode* head, int k) {
        // A dummy node gives the first group a node before it, like every other group.
        ListNode dummy(0, head);
        ListNode* before = &dummy;  // the node just before the next group

        while (true) {
            // Look exactly k nodes ahead; fewer than k left means the rest stays as it is.
            ListNode* kth = before;
            for (int i = 0; i < k; i++) {
                kth = kth->next;
                if (!kth) return dummy.next;
            }
            ListNode* after = kth->next;

            // Reverse the group. prev starts at `after`, so the group's first node (its new
            // tail) points at the rest of the list without a separate step.
            ListNode* first = before->next;
            ListNode *prev = after, *cur = first;
            while (cur != after) {
                ListNode* next = cur->next;
                cur->next = prev;
                prev = cur;
                cur = next;
            }

            before->next = kth;  // stitch the left side to the group's new first node
            before = first;      // the new tail is the node before the next group
        }
    }
};
