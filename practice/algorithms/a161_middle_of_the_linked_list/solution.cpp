#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    ListNode* middleNode(ListNode* head) {
        // fast moves two nodes for each one slow moves, so slow is always halfway to fast.
        ListNode *slow = head, *fast = head;
        // Stop when fast is on the last node (odd length) or past it (even length): slow is
        // then at index n / 2, the middle or the second of the two central nodes.
        while (fast && fast->next) {
            slow = slow->next;
            fast = fast->next->next;
        }
        return slow;
    }
};
