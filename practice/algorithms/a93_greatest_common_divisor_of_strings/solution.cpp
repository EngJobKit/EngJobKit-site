#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    string gcdOfStrings(string str1, string str2) {
        // If some x divides both, str1 is x repeated a times and str2 is x repeated b times, so
        // both concatenations are x repeated a + b times. If they differ, no common divisor exists.
        if (str1 + str2 != str2 + str1) return "";
        // Both strings are repeats of one block, and the longest common divisor is the prefix
        // whose length is the gcd of the two lengths (std::gcd, from <numeric>).
        return str1.substr(0, gcd(str1.size(), str2.size()));
    }
};
