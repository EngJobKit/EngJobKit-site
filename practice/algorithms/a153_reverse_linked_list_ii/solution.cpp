#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    ListNode* reverseBetween(ListNode* head, int left, int right) {
        // The dummy gives the stretch a node before it even when left = 1.
        ListNode dummy(0, head);

        // The dummy is position 0, so left - 1 steps reach the node before position left.
        ListNode* before = &dummy;
        for (int i = 0; i < left - 1; i++) before = before->next;

        // Reverse the right - left + 1 nodes of the stretch.
        ListNode* first = before->next;  // becomes the stretch's last node
        ListNode *prev = nullptr, *cur = first;
        for (int i = 0; i <= right - left; i++) {
            ListNode* next = cur->next;
            cur->next = prev;
            prev = cur;
            cur = next;
        }

        // prev is the stretch's new first node, cur the first node after it: stitch both ends.
        before->next = prev;
        first->next = cur;
        return dummy.next;
    }
};
