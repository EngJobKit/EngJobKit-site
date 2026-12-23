#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    ListNode* partition(ListNode* head, int x) {
        // Two lists built from the existing nodes: values below x, and the rest. The dummies
        // live on the stack, so there is nothing to free, and they make appending uniform even
        // while a list is empty.
        ListNode beforeDummy, afterDummy;
        ListNode *beforeTail = &beforeDummy, *afterTail = &afterDummy;

        for (ListNode* node = head; node; node = node->next) {
            // Appending in visiting order keeps each group in its original order.
            if (node->val < x) {
                beforeTail->next = node;
                beforeTail = node;
            } else {
                afterTail->next = node;
                afterTail = node;
            }
        }

        afterTail->next = nullptr;  // it may still point at a node that went to `before`
        beforeTail->next = afterDummy.next;  // the small values, then the rest
        return beforeDummy.next;
    }
};
