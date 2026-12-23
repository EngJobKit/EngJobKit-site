#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    int maxOperations(vector<int>& nums, int k) {
        // x can only pair with k - x, and any copy of k - x is as good as any other, so pairing
        // greedily, as soon as a partner is available, never loses an operation.
        unordered_map<int, int> waiting;  // value -> unpaired copies seen so far
        waiting.reserve(nums.size());
        int ops = 0;
        for (int x : nums) {
            int need = k - x;  // k and x are positive and at most 10^9: no overflow
            // find, not waiting[need]: operator[] would insert every missing partner as a 0.
            auto it = waiting.find(need);
            if (it != waiting.end() && it->second > 0) {
                it->second--;  // use up one waiting copy of the partner
                ops++;
            } else {
                // No partner yet: x waits. It is added only after the lookup, so it can never pair
                // with itself (a value equal to k / 2 needs a second copy).
                waiting[x]++;
            }
        }
        return ops;
    }
};
