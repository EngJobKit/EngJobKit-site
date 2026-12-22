#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    int longestConsecutive(vector<int>& nums) {
        // A hash set answers "is v present?" in O(1) on average, and drops duplicates.
        unordered_set<int> values(nums.begin(), nums.end());
        int best = 0;  // stays 0 for an empty array

        // Loop over the set, not nums: a start value repeated many times in nums would otherwise
        // walk the same run once per copy.
        for (int x : values) {
            if (values.contains(x - 1)) continue;  // x is inside a run; that run's start counts it

            // x starts a run: walk upwards while the next value is present. (The values stay
            // within 10^9 of zero, so x - 1 and end + 1 can't overflow.)
            int end = x;
            while (values.contains(end + 1)) end++;
            // Each value is walked over only from its own run's start, so all the walks together
            // take at most n steps: O(n) overall.
            best = max(best, end - x + 1);  // x..end inclusive holds end - x + 1 values
        }
        return best;
    }
};
