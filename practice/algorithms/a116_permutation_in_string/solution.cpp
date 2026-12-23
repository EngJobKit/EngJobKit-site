#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    bool checkInclusion(string s1, string s2) {
        const int m = (int)s1.size(), n = (int)s2.size();
        if (m > n) return false;  // no substring of s2 is long enough
        // need[c]: how many more c's the window needs to match s1. Positive = still missing,
        // 0 = exactly enough, negative = too many (a letter s1 lacks goes negative at once).
        array<int, 26> need{};  // {} sets every count to 0
        for (char c : s1) need[c - 'a']++;
        // The total of the positive need values: how many of s1's letters the window lacks.
        int missing = m;
        for (int right = 0; right < n; right++) {
            int c = s2[right] - 'a';
            if (need[c] > 0) missing--;  // a letter we still needed, not a spare
            need[c]--;
            // Keep the window at m letters: once it is longer, s2[right - m] leaves.
            if (right >= m) {
                int d = s2[right - m] - 'a';
                need[d]++;
                if (need[d] > 0) missing++;  // it was needed: the window is now short of d
            }
            // m letters that include all of s1's letters have room for nothing else.
            if (missing == 0) return true;
        }
        return false;
    }
};
