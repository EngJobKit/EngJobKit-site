#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    bool isNStraightHand(vector<int>& hand, int groupSize) {
        if (hand.size() % groupSize != 0) return false;
        map<int, int> count;  // ordered, so we can walk the numbers from smallest to largest
        for (int card : hand) count[card]++;
        // Every copy of x still left must be the lowest card of its group, so `starts` groups
        // x, x + 1, ..., x + groupSize - 1 are forced.
        for (auto& [x, left] : count) {
            int starts = left;  // copy it: the loop below sets `left` to 0
            if (starts == 0) continue;  // used up by groups that started lower down
            for (int card = x; card < x + groupSize; card++) {
                auto it = count.find(card);
                if (it == count.end() || it->second < starts) return false;
                it->second -= starts;
            }
        }
        return true;
    }
};
