#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    ListNode* rotateRight(ListNode* head, int k) {
        if (!head) return nullptr;  // nothing to rotate (and k % 0 is undefined behaviour)

        // One pass finds the length and the last node.
        int n = 1;
        ListNode* tail = head;
        while (tail->next) {
            tail = tail->next;
            n++;
        }

        // Rotating by n is the identity, so only k mod n matters.
        k %= n;
        if (k == 0) return head;

        // The last k nodes move to the front; the new tail is node n - k (n - k - 1 steps on).
        ListNode* newTail = head;
        for (int i = 0; i < n - k - 1; i++) newTail = newTail->next;
        ListNode* newHead = newTail->next;

        tail->next = head;        // the old tail leads to the old head
        newTail->next = nullptr;  // and the new tail ends the list
        return newHead;
    }
};
