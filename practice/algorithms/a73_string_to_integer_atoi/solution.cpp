#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    int myAtoi(string s) {
        size_t n = s.size(), i = 0;  // one index that only moves forward; check i < n first

        // Step 1: skip leading spaces (only ' ', not tabs or newlines).
        while (i < n && s[i] == ' ') i++;

        // Step 2: at most one sign.
        int sign = 1;
        if (i < n && (s[i] == '+' || s[i] == '-')) {
            if (s[i] == '-') sign = -1;
            i++;
        }

        // Step 3: digits. result is the magnitude; the sign is applied at the end.
        int result = 0;
        while (i < n && s[i] >= '0' && s[i] <= '9') {
            int d = s[i] - '0';
            // Would result * 10 + d pass INT_MAX? Check before updating, using only values that
            // fit in an int: signed overflow is undefined behavior in C++. A negative magnitude
            // past INT_MAX is at least 2^31, so INT_MIN is the answer (exact for 2^31, clamped
            // beyond it).
            if (result > (INT_MAX - d) / 10) return sign == 1 ? INT_MAX : INT_MIN;
            result = result * 10 + d;
            i++;
        }

        // Step 4: with no digits, result is still 0. Step 5 (clamping) happened in the loop.
        return sign * result;
    }
};
