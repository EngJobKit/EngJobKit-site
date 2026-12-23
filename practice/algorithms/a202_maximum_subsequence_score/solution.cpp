#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    long long maxScore(vector<int>& nums1, vector<int>& nums2, int k) {
        // Walk the indices from the largest nums2 to the smallest. At each step the current nums2
        // value is the smallest seen so far, so it can serve as the minimum of any set chosen from
        // the indices seen so far, and the best such set takes their k largest nums1 values.
        int n = nums1.size();
        vector<pair<int, int>> pairs(n);  // (nums2, nums1)
        for (int i = 0; i < n; i++) pairs[i] = {nums2[i], nums1[i]};
        sort(pairs.rbegin(), pairs.rend());  // reverse iterators: largest nums2 first

        // A min-heap of the k largest nums1 values seen so far, and their sum. The sum reaches
        // 10^10 and the score 10^15, so both are long long.
        priority_queue<int, vector<int>, greater<int>> chosen;
        long long total = 0, best = 0;

        for (const auto& [minimum, value] : pairs) {
            chosen.push(value);
            total += value;
            if ((int)chosen.size() > k) {  // keep only the k largest
                total -= chosen.top();
                chosen.pop();
            }
            if ((int)chosen.size() == k) {
                // Every chosen index has nums2 >= minimum: this is at most their real score.
                best = max(best, total * minimum);
            }
        }
        return best;
    }
};
