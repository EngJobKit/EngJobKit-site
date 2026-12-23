#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    int longestPalindrome(string s) {
        // A palindrome is pairs of equal letters, mirrored, plus at most one middle letter.
        // Count each letter. 'A'..'Z' and 'a'..'z' are all below 128, so an array indexed by
        // the char itself is the table ({} starts every count at zero).
        array<int, 128> counts{};
        for (char ch : s) counts[ch]++;

        int length = 0;
        bool hasLeftover = false;
        for (int c : counts) {
            length += c / 2 * 2;              // every pair of this letter: one on each side
            if (c % 2 == 1) hasLeftover = true;  // an odd count leaves one copy unpaired
        }

        // One unpaired letter, from any letter with an odd count, can sit in the middle.
        return hasLeftover ? length + 1 : length;
    }
};
