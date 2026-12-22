#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    ListNode* mergeKLists(vector<ListNode*>& lists) {
        // The heap holds the current head of every list that still has nodes, so at most k
        // entries and O(log k) per operation. A priority_queue keeps the *largest* element on
        // top, so the comparison is reversed (>) to get the smallest. It needs a comparison of
        // its own in any case: the default would compare the pointers, not the values. Equal
        // values need no tie-breaker: either node may come out first.
        auto later = [](const ListNode* a, const ListNode* b) { return a->val > b->val; };
        priority_queue<ListNode*, vector<ListNode*>, decltype(later)> heap(later);
        for (ListNode* node : lists) {
            if (node) heap.push(node);  // skip empty lists
        }

        ListNode dummy;  // a placeholder in front of the output (on the stack): no first-node case
        ListNode* tail = &dummy;
        while (!heap.empty()) {
            ListNode* node = heap.top();  // the smallest node not merged yet
            heap.pop();
            tail->next = node;  // relink the existing node instead of copying it
            tail = node;
            if (node->next) heap.push(node->next);  // its list's next node is the new head
        }
        // The last node popped was the last of its list, so its next is already nullptr.
        return dummy.next;
    }
};
