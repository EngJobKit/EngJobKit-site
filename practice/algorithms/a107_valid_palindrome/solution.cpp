#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    bool isPalindrome(string s) {
        // Compare s with its own reverse without building a cleaned copy: one pointer walks in from
        // each end, and characters that don't count are skipped instead of removed.
        int lo = 0, hi = (int)s.size() - 1;
        while (lo < hi) {
            // isalnum and tolower take an int that must fit in an unsigned char: a plain char can be
            // negative, which is undefined behaviour, so convert first.
            unsigned char left = s[lo], right = s[hi];
            if (!isalnum(left)) {
                lo++;  // a space or punctuation on the left: skip it, compare nothing
            } else if (!isalnum(right)) {
                hi--;  // the same on the right
            } else if (tolower(left) != tolower(right)) {
                return false;  // two characters that should mirror each other differ
            } else {
                lo++;  // this pair matches; move on to the next pair inwards
                hi--;
            }
        }
        // The pointers met: every pair matched. A string with no letters or digits is a palindrome.
        return true;
    }
};
