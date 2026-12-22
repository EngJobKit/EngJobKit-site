#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    int lengthOfLIS(vector<int>& nums) {
        // tails[k] = the smallest value that can end a strictly increasing subsequence of
        // length k + 1, among the numbers seen so far. A smaller tail is never worse: anything
        // that could follow a bigger tail could also follow it. tails is strictly increasing,
        // so each number's place in it can be found by binary search.
        //
        // (The O(n^2) dynamic programming answer is: ending[i] = 1 + max(ending[j]) over the
        // j < i with nums[j] < nums[i]; the result is max(ending). This is the O(n log n)
        // follow-up.)
        vector<int> tails;
        for (int x : nums) {
            // The first tail >= x. lower_bound (not upper_bound) keeps the run *strictly*
            // increasing: an equal value replaces its twin instead of extending the run.
            auto it = lower_bound(tails.begin(), tails.end(), x);
            if (it == tails.end()) {
                tails.push_back(x);  // x is bigger than every tail: the longest run grows by one
            } else {
                *it = x;  // a run of the same length can now end in x, a smaller tail
            }
        }
        // tails may not be a real subsequence (for [3, 4, 1] it ends as [1, 4]), but its
        // length is the length of the longest one.
        return tails.size();
    }
};
