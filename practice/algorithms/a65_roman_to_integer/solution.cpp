#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    int romanToInt(string s) {
        int total = 0;
        for (size_t i = 0; i < s.size(); i++) {
            int v = value(s[i]);
            // In a valid numeral the values never increase from left to right, except in the six
            // subtractive pairs (IV, IX, XL, XC, CD, CM), where a smaller symbol comes right before
            // a larger one. That smaller symbol counts negative: IX = -1 + 10 = 9.
            // The bounds check comes first, so the last symbol never reads past the end.
            if (i + 1 < s.size() && v < value(s[i + 1])) {
                total -= v;
            } else {
                total += v;  // the last symbol is always added: nothing follows it
            }
        }
        return total;
    }

private:
    // Seven fixed keys: a switch is simpler and faster than a map.
    static int value(char ch) {
        switch (ch) {
            case 'I': return 1;
            case 'V': return 5;
            case 'X': return 10;
            case 'L': return 50;
            case 'C': return 100;
            case 'D': return 500;
            default: return 1000;  // 'M'
        }
    }
};
