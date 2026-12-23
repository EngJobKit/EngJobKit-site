#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    string intToRoman(int num) {
        // The seven symbols plus the six subtractive pairs, from largest to smallest. Treating
        // each pair as a symbol of its own means the loop never has to think about subtraction.
        static const pair<int, const char*> table[] = {
            {1000, "M"}, {900, "CM"}, {500, "D"}, {400, "CD"}, {100, "C"}, {90, "XC"}, {50, "L"},
            {40, "XL"},  {10, "X"},   {9, "IX"},  {5, "V"},    {4, "IV"},  {1, "I"},
        };
        string out;
        for (auto [value, symbol] : table) {
            // Greedy: write the largest value that still fits, as often as it fits. Only M, C, X
            // and I can fit more than once (at most three times); each pair fits at most once.
            while (num >= value) {
                out += symbol;
                num -= value;
            }
        }
        return out;
    }
};
