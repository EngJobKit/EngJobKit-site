#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    void merge(vector<int>& nums1, int m, vector<int>& nums2, int n) {
        // Fill nums1 from the back: its last n slots are free, and the largest value not yet
        // placed is the larger of the two last unread values. Writing from the back never
        // overwrites a value of nums1 that hasn't been read.
        int i = m - 1;          // last unread value of nums1
        int j = n - 1;          // last unread value of nums2
        int write = m + n - 1;  // the slot to fill next
        // When nums2 is used up, the rest of nums1 is already in place.
        while (j >= 0) {
            if (i >= 0 && nums1[i] > nums2[j]) {
                nums1[write--] = nums1[i--];
            } else {
                nums1[write--] = nums2[j--];
            }
        }
    }
};
