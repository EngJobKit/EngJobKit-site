#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    vector<vector<int>> threeSum(vector<int>& nums) {
        // Sorting lets two pointers find each pair in O(n) (instead of a set per first number),
        // and puts equal values next to each other, so repeated triplets are easy to skip.
        vector<int> sorted = nums;  // a copy: nums is a reference to the caller's vector
        sort(sorted.begin(), sorted.end());
        // A signed length. sorted.size() is unsigned, so sorted.size() - 2 would wrap around to a
        // huge number when there are fewer than two elements.
        int n = sorted.size();
        vector<vector<int>> triplets;

        for (int i = 0; i < n - 2; i++) {  // never runs when there are fewer than three numbers
            if (sorted[i] > 0) break;  // the smallest of the three is positive: no total can be 0
            // Same first value as the previous i: every pair it could use, the previous i could
            // use too. Keep the FIRST copy, so [-1, -1, 2] is still found.
            if (i > 0 && sorted[i] == sorted[i - 1]) continue;

            // Two Sum on the sorted rest of the array: find a pair that adds up to -sorted[i].
            int lo = i + 1, hi = n - 1;
            while (lo < hi) {
                int total = sorted[i] + sorted[lo] + sorted[hi];  // at most 3 * 10^5: fits
                if (total < 0) {
                    lo++;  // too small even with the largest partner left: drop sorted[lo]
                } else if (total > 0) {
                    hi--;  // too big even with the smallest partner left: drop sorted[hi]
                } else {
                    triplets.push_back({sorted[i], sorted[lo], sorted[hi]});
                    // Step past every copy of both values, or this triplet is found again.
                    int lowValue = sorted[lo], highValue = sorted[hi];
                    while (lo < hi && sorted[lo] == lowValue) lo++;
                    while (lo < hi && sorted[hi] == highValue) hi--;
                }
            }
        }
        return triplets;
    }
};
