#include <bits/stdc++.h>
using namespace std;

class Solution {
    static bool isVowel(char c) {
        return c == 'a' || c == 'e' || c == 'i' || c == 'o' || c == 'u';
    }

public:
    int maxVowels(string s, int k) {
        int count = 0;  // vowels in the window s[right - k + 1 .. right]
        int best = 0;
        for (int right = 0; right < (int)s.size(); right++) {
            if (isVowel(s[right])) count++;  // s[right] enters the window
            if (right >= k && isVowel(s[right - k])) count--;  // s[right - k] leaves it
            if (right >= k - 1) {  // the window is full: it is a real candidate
                best = max(best, count);
                if (best == k) return k;  // all vowels: no window can do better
            }
        }
        return best;
    }
};
