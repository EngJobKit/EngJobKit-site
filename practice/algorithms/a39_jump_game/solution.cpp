#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    bool canJump(vector<int>& nums) {
        // If you can reach index j you can reach every index before it (a shorter jump from the
        // same place lands on it), so the reachable indices are always 0..reach. That single
        // number replaces the whole "can I get here?" DP table.
        int reach = 0;
        for (int i = 0; i < (int)nums.size(); i++) {
            // No reachable index jumps as far as i, so neither i nor anything after it
            // (including the last index) can be reached.
            if (i > reach) return false;
            reach = max(reach, i + nums[i]);  // i is reachable: extend by its own jump
        }
        return true;  // every index was within reach, the last one included
    }
};
