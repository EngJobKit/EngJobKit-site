#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    int reverse(int x) {
        int rev = 0;
        while (x != 0) {
            // Pop the last digit. C++'s % keeps the sign of x (-563 % 10 is -3) and / rounds
            // toward zero, so a negative x gives negative digits and rev stays negative too.
            // That avoids abs(x), which overflows (undefined behaviour) for INT_MIN.
            int digit = x % 10;
            x /= 10;
            // The push, rev * 10 + digit, must not overflow (signed overflow is undefined
            // behaviour), so check first with values that fit. INT_MAX is 2,147,483,647 and
            // INT_MIN is -2,147,483,648.
            if (rev > INT_MAX / 10 || (rev == INT_MAX / 10 && digit > 7)) return 0;
            if (rev < INT_MIN / 10 || (rev == INT_MIN / 10 && digit < -8)) return 0;
            rev = rev * 10 + digit;
        }
        return rev;
    }
};
