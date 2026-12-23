#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    vector<int> twoSum(vector<int>& numbers, int target) {
        // numbers is sorted, so the smallest and largest candidates sit at the two ends. Comparing
        // their sum with target rules one of them out of every pair, for good.
        int lo = 0, hi = (int)numbers.size() - 1;
        while (lo < hi) {  // lo < hi: an element can't be paired with itself
            int total = numbers[lo] + numbers[hi];  // at most 2 * 10^5 here: no overflow
            if (total == target) {
                return {lo + 1, hi + 1};  // the problem counts positions from 1
            }
            if (total < target) {
                lo++;  // too small even with the largest partner left: numbers[lo] is in no pair
            } else {
                hi--;  // too big even with the smallest partner left: numbers[hi] is in no pair
            }
        }
        return {};  // not reached: every input has exactly one answer
    }
};
