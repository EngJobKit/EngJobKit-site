#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    bool closeStrings(string word1, string word2) {
        // A shortcut: no operation changes the length.
        if (word1.size() != word2.size()) return false;

        // Each word's letter counts, in 26 slots. Operation 1 only reorders, so these are all
        // that matter.
        array<int, 26> counts1{}, counts2{};
        for (char ch : word1) counts1[ch - 'a']++;
        for (char ch : word2) counts2[ch - 'a']++;

        // Invariant 1: the set of letters that occur. Operation 2 only swaps letters that are
        // both present, so no letter can appear or disappear.
        for (int i = 0; i < 26; i++) {
            if ((counts1[i] == 0) != (counts2[i] == 0)) return false;
        }

        // Invariant 2: the counts, ignoring which letter has which. Operation 2 hands them
        // around between letters but never changes them. The letter sets match, so both arrays
        // have the same number of zeros, and sorting lines up the real counts.
        sort(counts1.begin(), counts1.end());
        sort(counts2.begin(), counts2.end());
        return counts1 == counts2;  // std::array compares element by element
    }
};
