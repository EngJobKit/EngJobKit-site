#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    int countSubstrings(string s) {
        // Every palindrome has a center: a character for odd lengths ("eve" around "v"), or the
        // gap between two characters for even lengths ("oo"). Around one center the palindromes
        // are nested, and the first mismatch ends them all. So grow outwards from each of the
        // 2n - 1 centers and count every step that still matches.
        int n = s.size();
        int count = 0;
        for (int center = 0; center < 2 * n - 1; center++) {
            // Even center numbers sit on a character (lo == hi), odd ones on the gap after it.
            int lo = center / 2;
            int hi = lo + center % 2;
            while (lo >= 0 && hi < n && s[lo] == s[hi]) {
                count++;  // s[lo..hi] is a palindrome
                lo--;
                hi++;
            }
        }
        return count;
    }
};
