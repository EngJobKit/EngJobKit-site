#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    string longestPalindrome(string s) {
        // Every palindrome grows outwards from its center, so try every center instead of
        // every substring. Keep the best as indices: calling substr() inside the loop would copy
        // characters on every step.
        int start = 0, end = 0;  // the best palindrome so far is s[start..end - 1]
        for (int i = 0; i < (int)s.size(); i++) {
            // Odd lengths are centered on s[i] ("aba"); even lengths on the gap after it ("abba").
            for (auto [lo, hi] : {expand(s, i, i), expand(s, i, i + 1)}) {
                if (hi - lo > end - start) {
                    start = lo;
                    end = hi;
                }
            }
        }
        return s.substr(start, end - start);  // substr takes a start and a length, not an end
    }

private:
    // Grow s[lo..hi] outwards while both ends match. Returns the half-open range [lo, hi) of the
    // longest palindrome around this center (empty if s[lo] != s[hi]). s is a const reference:
    // passing it by value would copy the whole string for every center.
    pair<int, int> expand(const string& s, int lo, int hi) {
        // lo is an int because it goes down to -1, so the unsigned size() is cast to match.
        while (lo >= 0 && hi < (int)s.size() && s[lo] == s[hi]) {
            lo--;
            hi++;
        }
        // The loop stops one step past the palindrome on each side.
        return {lo + 1, hi};
    }
};
