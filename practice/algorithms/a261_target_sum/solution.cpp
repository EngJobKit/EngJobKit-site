#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    int findTargetSumWays(vector<int>& nums, int target) {
        // With P the sum of the "+" numbers and N the sum of the "-" numbers, P - N = target and
        // P + N = total, so P = (total + target) / 2: count the subsets of nums that add up to P.
        int total = accumulate(nums.begin(), nums.end(), 0);
        if (abs(target) > total || (total + target) % 2 != 0) {
            return 0;  // out of reach, or P would not be a whole number
        }
        int goal = (total + target) / 2;

        // ways[a] = the number of subsets of the numbers seen so far that add up to a. With at
        // most 30 numbers there are at most 2^30 subsets, so every count fits in an int.
        vector<int> ways(goal + 1, 0);
        ways[0] = 1;  // the empty subset
        for (int x : nums) {
            // Downwards, so ways[a - x] still excludes x: each number is used at most once.
            // A 0 doubles every count, like the two signs of +0 and -0.
            for (int a = goal; a >= x; a--) {
                ways[a] += ways[a - x];
            }
        }
        return ways[goal];
    }
};
