#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    string largestNumber(vector<int>& nums) {
        // Work with the digits as text: the answer can be far too long for any integer type.
        vector<string> pieces;
        pieces.reserve(nums.size());
        for (int x : nums) pieces.push_back(to_string(x));

        // a goes before b when a + b is the larger number (same length, so comparing the
        // strings compares the numbers). sort needs a strict "comes before": >, never >=.
        sort(pieces.begin(), pieces.end(),
             [](const string& a, const string& b) { return a + b > b + a; });

        // Sorted best first: if the first piece is "0", they all are, and the answer is "0".
        if (pieces[0] == "0") return "0";
        string out;
        for (const string& p : pieces) out += p;
        return out;
    }
};
