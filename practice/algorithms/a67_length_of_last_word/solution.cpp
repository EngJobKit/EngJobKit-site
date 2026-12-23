#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    int lengthOfLastWord(string s) {
        // Only the end of the string matters, so read it backwards: the last word is the first
        // word met from the right. No split, no copy of the string: O(1) extra space.
        // A signed index: it must be able to reach -1, which a size_t can't.
        int i = (int)s.size() - 1;

        // Phase 1: skip the trailing spaces. There is at least one word, so a letter stops this
        // loop before i runs off the start.
        while (s[i] == ' ') i--;
        int end = i;  // the last character of the last word

        // Phase 2: walk left over the word, until a space or the start of the string. The
        // bounds check must come first, or s[-1] reads out of range.
        while (i >= 0 && s[i] != ' ') i--;

        // The word is s[i + 1 .. end], so its length is end - i (i may be -1 here).
        return end - i;
    }
};
