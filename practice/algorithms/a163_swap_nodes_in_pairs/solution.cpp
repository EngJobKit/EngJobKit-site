#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    ListNode* swapPairs(ListNode* head) {
        // The dummy gives the first pair a node before it too.
        ListNode dummy(0, head);
        ListNode* prev = &dummy;  // the node just before the next pair

        while (prev->next && prev->next->next) {
            ListNode* first = prev->next;
            ListNode* second = first->next;
            // Three links change; this order never loses the rest of the list.
            first->next = second->next;
            second->next = first;
            prev->next = second;
            prev = first;  // first is now the pair's second node
        }
        return dummy.next;  // the old head is now second
    }
};
