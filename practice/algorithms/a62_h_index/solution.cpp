#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    int hIndex(vector<int>& citations) {
        int n = citations.size();
        // h can't exceed n, so a paper cited more than n times counts like one cited n times.
        // Count papers into n + 1 buckets instead of sorting; buckets[n] means "n or more".
        vector<int> buckets(n + 1, 0);
        for (int c : citations) buckets[min(c, n)]++;

        // Walk h downwards; papers = how many papers have at least h citations.
        int papers = 0;
        for (int h = n; h >= 0; h--) {
            papers += buckets[h];
            if (papers >= h) return h;  // the first h that works is the largest
        }
        return 0;  // not reached: h = 0 always works
    }
};
