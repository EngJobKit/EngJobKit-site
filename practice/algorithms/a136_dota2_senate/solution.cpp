#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    string predictPartyVictory(string senate) {
        // Greedy: on their turn, a senator removes the opposing senator who would act next
        // (wrapping around into the next round). Any other opponent acts later, so removing the
        // next one is never worse.
        int n = senate.size();
        // The senators of each party who still vote, in the order of their next turns.
        queue<int> radiant, dire;
        for (int i = 0; i < n; i++) {
            if (senate[i] == 'R') radiant.push(i);
            else dire.push(i);
        }
        while (!radiant.empty() && !dire.empty()) {
            // The smaller front acts first and removes the other front.
            int r = radiant.front(), d = dire.front();
            radiant.pop();
            dire.pop();
            // The one who acted votes again next round: + n puts it behind this round's indices.
            if (r < d) radiant.push(r + n);
            else dire.push(d + n);
        }
        return radiant.empty() ? "Dire" : "Radiant";
    }
};
