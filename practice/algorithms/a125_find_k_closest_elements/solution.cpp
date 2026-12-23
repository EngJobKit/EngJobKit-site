#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    vector<int> findClosestElements(vector<int>& arr, int k, int x) {
        // The k closest elements form a window arr[i .. i + k - 1]; binary search for its start.
        int lo = 0, hi = (int)arr.size() - k;
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            // The windows starting at mid and mid + 1 differ only in arr[mid] and arr[mid + k].
            // Signed differences, not absolute values: if arr[mid + k] is strictly closer, the
            // answer starts after mid; otherwise arr[mid] wins (ties go to the smaller value).
            if (x - arr[mid] > arr[mid + k] - x) lo = mid + 1;
            else hi = mid;
        }
        return vector<int>(arr.begin() + lo, arr.begin() + lo + k);
    }
};
