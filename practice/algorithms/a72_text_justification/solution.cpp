#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    vector<string> fullJustify(vector<string>& words, int maxWidth) {
        vector<string> lines;
        int n = words.size();
        int i = 0;
        while (i < n) {
            // Phase 1, greedy packing: take words i..j-1 while they still fit with one space
            // between neighbours. `width` counts the letters plus those single spaces.
            int j = i + 1;
            int width = words[i].size();
            while (j < n && width + 1 + (int)words[j].size() <= maxWidth) {  // + 1: the space
                width += 1 + words[j].size();
                j++;
            }
            // Phase 2: turn those words into one line of exactly maxWidth characters.
            lines.push_back(buildLine(words, i, j, maxWidth, j == n));
            i = j;
        }
        return lines;
    }

private:
    static string buildLine(const vector<string>& words, int i, int j, int maxWidth, bool last) {
        string line;
        line.reserve(maxWidth);
        int gaps = j - i - 1;
        if (last || gaps == 0) {
            // The last line, and any line with a single word, is left-justified: single spaces,
            // then pad the right end. Checking this first also means we never divide by 0 gaps.
            for (int k = i; k < j; k++) {
                if (k > i) line += ' ';
                line += words[k];
            }
            line.append(maxWidth - line.size(), ' ');
            return line;
        }

        // Share the spaces as evenly as possible: every gap gets `each`, and the first `extra`
        // gaps (the leftmost ones) get one more, so the line comes out exactly maxWidth long.
        int letters = 0;
        for (int k = i; k < j; k++) letters += words[k].size();
        int spaces = maxWidth - letters;
        int each = spaces / gaps, extra = spaces % gaps;
        for (int k = i; k < j - 1; k++) {
            line += words[k];
            line.append(each + (k - i < extra ? 1 : 0), ' ');
        }
        line += words[j - 1];  // no gap after the last word
        return line;
    }
};
