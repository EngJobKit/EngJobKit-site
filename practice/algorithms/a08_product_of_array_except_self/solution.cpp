#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    vector<int> productExceptSelf(vector<int>& nums) {
        // answer[i] = (product of everything left of i) * (product of everything right of i).
        // Both sides are running products, so two passes replace the O(n^2) recomputation.
        // int is wide enough: every prefix and suffix product fits by the constraints, and the
        // answers themselves are returned as ints.
        int n = nums.size();  // signed, so the right pass can count down past 0 and stop
        vector<int> answer(n);  // the left pass writes every slot before the right pass reads it

        int left = 1;  // product of nums[0..i-1]: nothing yet, so 1
        for (int i = 0; i < n; i++) {
            answer[i] = left;  // write first, so nums[i] is not included...
            left *= nums[i];  // ...then extend the product for the next slot
        }

        int right = 1;  // product of nums[i+1..n-1]
        for (int i = n - 1; i >= 0; i--) {
            answer[i] *= right;  // left part (already stored) times right part
            right *= nums[i];
        }

        // Zeros need no special case, and n = 0 or 1 falls out of the loops: [] and [1].
        return answer;
    }
};
