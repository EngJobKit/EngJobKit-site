#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    vector<int> maxSlidingWindow(vector<int>& nums, int k) {
        const int n = (int)nums.size();
        // Indices of the elements that could still be some window's maximum, oldest at the
        // front. Their values strictly decrease from front to back, so the front is the maximum.
        deque<int> candidates;
        vector<int> result;
        result.reserve(n - k + 1);
        for (int i = 0; i < n; i++) {
            // An older element <= nums[i] can never be a maximum again: drop it from the back.
            while (!candidates.empty() && nums[candidates.back()] <= nums[i]) candidates.pop_back();
            candidates.push_back(i);
            // Index i - k has just left the window; if it is still a candidate, it is the front.
            if (candidates.front() == i - k) candidates.pop_front();
            // Record from the moment the first window is complete.
            if (i >= k - 1) result.push_back(nums[candidates.front()]);
        }
        return result;
    }
};
