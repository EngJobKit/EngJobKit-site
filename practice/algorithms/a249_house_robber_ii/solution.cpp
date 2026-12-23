#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    int rob(vector<int>& nums) {
        // The ring adds one pair of neighbours to a straight street: the first and last houses.
        // They can't both be robbed, so every valid plan leaves out house 0 or house n - 1.
        // Leaving out an end breaks the ring into a straight street: solve that twice.
        int n = nums.size();
        if (n == 1) return nums[0];  // both streets would be empty
        return max(robStreet(nums, 0, n - 2), robStreet(nums, 1, n - 1));
    }

private:
    // House Robber on the straight street nums[lo..hi].
    int robStreet(const vector<int>& nums, int lo, int hi) {
        // before1: the best total over the houses seen so far; before2: over all but the last.
        int before2 = 0, before1 = 0;
        for (int i = lo; i <= hi; i++) {
            int best = max(before1, before2 + nums[i]);  // skip house i, or rob it
            before2 = before1;
            before1 = best;
        }
        return before1;
    }
};
