#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    vector<bool> kidsWithCandies(vector<int>& candies, int extraCandies) {
        // Every kid is compared with the same number: the most anyone holds now. The extras go
        // to one kid at a time, so this maximum never changes. Find it once, before the loop.
        const int most = *max_element(candies.begin(), candies.end());

        vector<bool> result;
        result.reserve(candies.size());
        for (int count : candies) {
            // A tie for the most counts as the most, hence >= rather than >.
            result.push_back(count + extraCandies >= most);
        }
        return result;
    }
};
