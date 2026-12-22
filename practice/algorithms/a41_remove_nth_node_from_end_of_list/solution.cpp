#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    ListNode* removeNthFromEnd(ListNode* head, int n) {
        // A dummy node in front of head gives every node, the head included, a node before it.
        // Removing the head is then the same as removing any other node: no special case. It
        // lives on the stack, so there is nothing to delete afterwards.
        ListNode dummy(0, head);

        // Open a gap of n nodes between slow and fast. n is at most the length and fast starts
        // one node before head, so fast never runs off the list here.
        ListNode *slow = &dummy, *fast = &dummy;
        for (int i = 0; i < n; i++) fast = fast->next;

        // Move both until fast is on the last node. The gap is still n, so slow is now the
        // (n + 1)-th node from the end: the node just before the one to remove.
        while (fast->next) {
            slow = slow->next;
            fast = fast->next;
        }

        // Unlink the n-th node from the end. It isn't deleted: we didn't allocate it, and the
        // caller may still hold a pointer to it (say who frees it if you're asked).
        slow->next = slow->next->next;
        // Not `head`: if the head was the node removed, dummy.next is the new head.
        return dummy.next;
    }
};
