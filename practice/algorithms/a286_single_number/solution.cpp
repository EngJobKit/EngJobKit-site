#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    int singleNumber(vector<int>& nums) {
        // x ^ x == 0 and x ^ 0 == x, in any order: XOR everything and each pair cancels,
        // leaving the single number. Negative numbers' bits cancel the same way.
        int result = 0;
        for (int x : nums) result ^= x;
        return result;
    }
};
