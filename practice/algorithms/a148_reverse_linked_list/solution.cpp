#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    ListNode* reverseList(ListNode* head) {
        // prev heads the part already reversed (empty at first); cur heads the part still to do.
        ListNode *prev = nullptr, *cur = head;
        while (cur) {
            ListNode* next = cur->next;  // save the rest before overwriting the pointer
            cur->next = prev;            // flip this node's arrow to point backwards
            prev = cur;
            cur = next;
        }
        return prev;  // the old tail is the new head
    }
};
