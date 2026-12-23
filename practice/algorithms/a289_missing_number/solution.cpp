#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    int missingNumber(vector<int>& nums) {
        int n = nums.size();
        // 0 + 1 + ... + n is n * (n + 1) / 2. The list holds every number of the range but one,
        // so its sum falls short of that total by exactly the missing number. With n up to
        // 2 * 10^4, n * (n + 1) is about 4 * 10^8 and fits in an int; for a much larger n, use a
        // long long, or XOR, which can't overflow.
        int expected = n * (n + 1) / 2;
        int actual = accumulate(nums.begin(), nums.end(), 0);
        return expected - actual;
    }
};
