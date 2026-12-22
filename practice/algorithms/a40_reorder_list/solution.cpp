#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    void reorderList(ListNode* head) {
        // Nothing to reorder in a list of zero or one nodes (and fast->next would read through a
        // null pointer).
        if (!head || !head->next) return;
        ListNode* middle = endOfFirstHalf(head);
        ListNode* second = reverse(middle->next);
        middle->next = nullptr;  // cut: otherwise the merged list ends in a cycle
        weave(head, second);
    }

private:
    ListNode* endOfFirstHalf(ListNode* head) {
        // slow moves 1 step, fast 2: when fast can't take two more, slow is the middle.
        // For an even length it stops on the left middle, so the first half is never the shorter.
        ListNode *slow = head, *fast = head;
        while (fast->next && fast->next->next) {
            slow = slow->next;
            fast = fast->next->next;
        }
        return slow;
    }

    ListNode* reverse(ListNode* node) {
        ListNode* prev = nullptr;
        while (node) {
            ListNode* next = node->next;  // save the rest before overwriting the pointer
            node->next = prev;
            prev = node;
            node = next;
        }
        return prev;  // the old tail is the new head
    }

    void weave(ListNode* first, ListNode* second) {
        // second is as long as first, or one node shorter: stop when it runs out. first's last
        // node is then already in place, with next = nullptr from the cut.
        while (second) {
            ListNode *firstNext = first->next, *secondNext = second->next;
            first->next = second;
            second->next = firstNext;
            first = firstNext;
            second = secondNext;
        }
    }
};
