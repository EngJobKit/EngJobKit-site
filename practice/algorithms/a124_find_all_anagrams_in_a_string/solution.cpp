#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    vector<int> findAnagrams(string s, string p) {
        const int m = (int)p.size(), n = (int)s.size();
        // diff[c] = (count of c in the window) - (count of c in p); all 0 means an anagram.
        array<int, 26> diff{};
        for (char c : p) diff[c - 'a']--;
        int off = (int)count_if(diff.begin(), diff.end(), [](int d) { return d != 0; });
        vector<int> result;
        for (int right = 0; right < n; right++) {
            // s[right] enters: its diff goes up by 1.
            int c = s[right] - 'a';
            if (diff[c] == 0) off++;  // c was balanced and won't be
            if (++diff[c] == 0) off--;  // c is balanced now
            if (right >= m) {
                // s[right - m] leaves, keeping the window at m letters: its diff goes down by 1.
                int d = s[right - m] - 'a';
                if (diff[d] == 0) off++;
                if (--diff[d] == 0) off--;
            }
            // Every count matches p's, which also means the window has exactly m letters.
            if (off == 0) result.push_back(right - m + 1);
        }
        return result;
    }
};
