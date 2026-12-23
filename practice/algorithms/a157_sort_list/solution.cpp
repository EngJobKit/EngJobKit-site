#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    ListNode* sortList(ListNode* head) {
        // Top-down merge sort. Zero or one node is already sorted.
        if (!head || !head->next) return head;

        // Split at the middle and cut, so each half ends in nullptr.
        ListNode* middle = endOfFirstHalf(head);
        ListNode* second = middle->next;
        middle->next = nullptr;

        // The recursion is log n deep; the merge itself is a loop, so long lists are safe.
        return merge(sortList(head), sortList(second));
    }

private:
    ListNode* endOfFirstHalf(ListNode* head) {
        // Stop on the left middle: two nodes split into one and one, never two and zero.
        ListNode *slow = head, *fast = head;
        while (fast->next && fast->next->next) {
            slow = slow->next;
            fast = fast->next->next;
        }
        return slow;
    }

    ListNode* merge(ListNode* a, ListNode* b) {
        ListNode dummy;  // on the stack: nothing to free
        ListNode* tail = &dummy;
        while (a && b) {
            if (a->val <= b->val) {  // ties take from a: a stable sort
                tail->next = a;
                a = a->next;
            } else {
                tail->next = b;
                b = b->next;
            }
            tail = tail->next;
        }
        tail->next = a ? a : b;  // attach whatever is left
        return dummy.next;
    }
};
