#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    ListNode* mergeTwoLists(ListNode* list1, ListNode* list2) {
        // A dummy node in front of the output: appending the first node is like any other.
        // It lives on the stack, so there is nothing to free.
        ListNode dummy;
        ListNode* tail = &dummy;

        // Take the smaller front node each time; <= keeps equal values in list1-first order.
        while (list1 && list2) {
            if (list1->val <= list2->val) {
                tail->next = list1;
                list1 = list1->next;
            } else {
                tail->next = list2;
                list2 = list2->next;
            }
            tail = tail->next;
        }

        // One list ran out: the rest of the other is sorted and no smaller, so attach it whole.
        tail->next = list1 ? list1 : list2;
        return dummy.next;
    }
};
