#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    string reverseVowels(string s) {
        // s is our own copy (passed by value), and C++ strings are mutable: swap in place.
        // Two pointers from both ends, as when reversing an array, except that each one skips
        // over characters that aren't vowels.
        int lo = 0, hi = (int)s.size() - 1;
        while (lo < hi) {
            if (!isVowel(s[lo])) {
                lo++;
            } else if (!isVowel(s[hi])) {
                hi--;
            } else {
                swap(s[lo++], s[hi--]);
            }
        }
        return s;
    }

private:
    // Both cases count; y doesn't.
    static bool isVowel(char c) {
        switch (tolower((unsigned char)c)) {
            case 'a': case 'e': case 'i': case 'o': case 'u': return true;
            default: return false;
        }
    }
};
