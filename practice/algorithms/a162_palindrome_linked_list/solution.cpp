#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    bool isPalindrome(ListNode* head) {
        if (!head) return true;

        // Find the end of the first half (the middle node for odd lengths) and reverse the rest.
        ListNode* firstEnd = endOfFirstHalf(head);
        ListNode* second = reverse(firstEnd->next);

        // Compare the halves; the reversed second half is never the longer one.
        bool result = true;
        for (ListNode *a = head, *b = second; b; a = a->next, b = b->next) {
            if (a->val != b->val) {
                result = false;
                break;
            }
        }

        firstEnd->next = reverse(second);  // restore the caller's list
        return result;
    }

private:
    ListNode* endOfFirstHalf(ListNode* head) {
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
            ListNode* next = node->next;
            node->next = prev;
            prev = node;
            node = next;
        }
        return prev;
    }
};
