#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    vector<int> partitionLabels(string s) {
        array<int, 26> last{};  // the last index of each letter
        for (int i = 0; i < (int)s.size(); i++) last[s[i] - 'a'] = i;
        vector<int> sizes;
        int start = 0, end = 0;  // the current piece starts at start and must reach end
        for (int i = 0; i < (int)s.size(); i++) {
            // The piece must hold every copy of this letter.
            end = max(end, last[s[i] - 'a']);
            if (i == end) {
                // No letter seen since start appears after i: the earliest cut that works.
                sizes.push_back(end - start + 1);
                start = i + 1;
            }
        }
        return sizes;
    }
};
