#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    int findDuplicate(vector<int>& nums) {
        // Index i links to index nums[i]. Values are 1..n, so nothing links to index 0: the walk
        // from 0 is a linked list that runs into a cycle, and the cycle's entrance (the index
        // two different links point to) is the duplicate value.

        // Phase 1: slow follows one link, fast two, until they meet inside the cycle.
        int slow = 0, fast = 0;
        do {
            slow = nums[slow];
            fast = nums[nums[fast]];
        } while (slow != fast);

        // Phase 2: index 0 and the meeting point are the same distance from the entrance.
        slow = 0;
        while (slow != fast) {
            slow = nums[slow];
            fast = nums[fast];
        }
        return slow;
    }
};
