#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    vector<int> plusOne(vector<int>& digits) {
        // Add 1 at the last digit and carry to the left: trailing 9s become 0, and the first
        // digit below 9 (from the right) goes up by 1. Changes digits in place.
        for (int i = (int)digits.size() - 1; i >= 0; i--) {
            if (digits[i] < 9) {
                digits[i]++;  // no carry out of this digit: the rest stays as it is
                return digits;
            }
            digits[i] = 0;  // 9 + 1 = 10: write 0, carry 1 to the left
        }
        // Every digit was 9, and is now 0: the answer is 1 followed by those zeros and one
        // more. Writing the 1 over the first zero and appending a 0 avoids shifting everything.
        digits[0] = 1;
        digits.push_back(0);
        return digits;
    }
};
