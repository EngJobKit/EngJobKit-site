#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    int pairSum(ListNode* head) {
        // The length is even, so slow stops on index n / 2: the second half's first node.
        ListNode *slow = head, *fast = head;
        while (fast && fast->next) {
            slow = slow->next;
            fast = fast->next->next;
        }

        // Reverse the second half, then walk both halves in step: index i meets n - 1 - i.
        ListNode* second = reverse(slow);
        int best = 0;
        for (ListNode *a = head, *b = second; b; a = a->next, b = b->next) {
            best = max(best, a->val + b->val);  // at most 2 * 10^5: fits in an int
        }

        reverse(second);  // restore the caller's list
        return best;
    }

private:
    ListNode* reverse(ListNode* node) {
        ListNode* prev = nullptr;
        while (node) {
            ListNode* next = node->next;
            node->next = prev;
            prev = node;
            node = next;
        }
        return prev;
    }
};
