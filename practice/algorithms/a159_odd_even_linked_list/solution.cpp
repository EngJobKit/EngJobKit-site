#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    ListNode* oddEvenList(ListNode* head) {
        if (!head) return nullptr;

        // Unzip in place: odd and even are the tails of the two groups.
        ListNode *odd = head, *even = head->next, *evenHead = even;

        // The groups alternate, so each tail's next node sits one past the other tail.
        while (even && even->next) {
            odd->next = even->next;
            odd = odd->next;
            even->next = odd->next;
            even = even->next;
        }

        odd->next = evenHead;  // odd positions, then even; the even list already ends in nullptr
        return head;
    }
};
