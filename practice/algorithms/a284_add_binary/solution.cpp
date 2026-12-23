#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    string addBinary(string a, string b) {
        // Column addition, as on paper, from the rightmost (lowest) digit of each string.
        int i = a.size() - 1, j = b.size() - 1;
        int carry = 0;
        string digits;  // lowest digit first; reversed at the end
        // Keep going while either number has digits left or a carry is still waiting.
        while (i >= 0 || j >= 0 || carry > 0) {
            int total = carry;  // 0 to 3: two digits plus the carry
            if (i >= 0) total += a[i--] - '0';
            if (j >= 0) total += b[j--] - '0';  // a string that has run out adds 0
            digits.push_back('0' + total % 2);  // the digit written in this column
            carry = total / 2;                  // 2 or 3 carries 1 into the next column
        }
        // Appending then reversing once is O(n); inserting at the front each time is O(n^2).
        reverse(digits.begin(), digits.end());
        return digits;
    }
};
