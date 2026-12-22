#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    int combinationSum4(vector<int>& nums, int target) {
        // ways[t] = the number of ordered sequences of nums that add up to t.
        // A sequence for t starts with some x <= t, followed by any sequence for t - x, and
        // different first numbers give different sequences, so:
        //     ways[t] = the sum of ways[t - x] over the x in nums with x <= t
        vector<int> sorted = nums;  // a copy: nums is a reference to the caller's vector
        sort(sorted.begin(), sorted.end());  // lets the inner loop stop at the first overshoot

        // The answer fits in an int, but ways[t] for a smaller t may not: with even numbers and an
        // odd target the answer is 0 while the even entries grow huge. Overflowing an int is
        // undefined behaviour, so the table is unsigned: that wraps around modulo 2^32 by
        // definition, every entry stays right modulo 2^32, and the answer, which does fit, comes
        // out exact.
        vector<unsigned> ways(target + 1, 0);
        ways[0] = 1;  // the empty sequence is the one way to finish when nothing is left
        // The target loop is on the outside, so every first number is tried for every t and
        // 1 + 2 and 2 + 1 are both counted. (Numbers on the outside would count combinations.)
        for (int t = 1; t <= target; t++) {
            unsigned total = 0;
            for (int x : sorted) {
                if (x > t) break;  // x, and every larger number, overshoots t
                total += ways[t - x];  // the sequences that start with x
            }
            ways[t] = total;
        }
        return ways[target];
    }
};
