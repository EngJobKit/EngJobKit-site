#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    int jump(vector<int>& nums) {
        // BFS by levels without a queue: the indices reachable in at most k jumps form a prefix,
        // so each level is a window. end closes the current window; farthest is where the next
        // window will end.
        int n = nums.size();
        int jumps = 0, end = 0, farthest = 0;
        for (int i = 0; i < n - 1; i++) {  // no jump is needed out of the last index
            farthest = max(farthest, i + nums[i]);
            if (i == end) {
                // The whole window has been seen: one more jump reaches up to farthest.
                jumps++;
                end = farthest;
                if (end >= n - 1) break;
            }
        }
        return jumps;
    }
};
