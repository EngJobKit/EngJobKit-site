#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    bool isIsomorphic(string s, string t) {
        // Each character's partner so far, in both directions, indexed by character code. 0
        // means "no partner yet", which no printable character is. sToT keeps every character
        // of s renamed the same way; tToS stops two characters of s from sharing one new name.
        // 256 slots and the unsigned char casts cover any byte, so no index can be negative.
        array<unsigned char, 256> sToT{}, tToS{};
        for (size_t i = 0; i < s.size(); i++) {
            unsigned char a = s[i], b = t[i];
            if (sToT[a] == 0 && tToS[b] == 0) {
                // Both are new: record the pair in both directions.
                sToT[a] = b;
                tToS[b] = a;
            } else if (sToT[a] != b || tToS[b] != a) {
                // At least one of them is already paired with a different character.
                return false;
            }
        }
        // Every pair agreed with both tables: they describe one renaming that turns s into t.
        return true;
    }
};
