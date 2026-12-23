#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    ListNode* deleteDuplicates(ListNode* head) {
        // Sorted, so equal values form runs; a node survives only if its run has length 1.
        ListNode dummy(0, head);  // the head itself may be deleted
        ListNode* tail = &dummy;  // the last node known to survive
        ListNode* cur = head;

        while (cur) {
            if (cur->next && cur->next->val == cur->val) {
                // A run of two or more: skip it all, then unlink it. tail stays put, because
                // cur may start another run of duplicates. The skipped nodes aren't deleted:
                // the caller allocated them.
                int val = cur->val;
                while (cur && cur->val == val) cur = cur->next;
                tail->next = cur;
            } else {
                tail = cur;  // appears exactly once: keep it
                cur = cur->next;
            }
        }
        return dummy.next;
    }
};
