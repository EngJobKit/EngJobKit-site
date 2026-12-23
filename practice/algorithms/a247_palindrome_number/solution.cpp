#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    bool isPalindrome(int x) {
        // A minus sign has no partner at the other end, and a number ending in 0 would have to
        // start with 0, which only 0 itself does.
        if (x < 0 || (x % 10 == 0 && x != 0)) return false;

        // Reverse only the back half of the digits. Reversing all of x could overflow an int
        // (undefined behaviour): the reverse of 1,999,999,999 is 9,999,999,991. Half of a
        // 10-digit number is at most 5 digits.
        int back = 0;
        while (x > back) {
            back = back * 10 + x % 10;  // append x's last digit to back
            x /= 10;  // and remove it from x
        }

        // Even digit count: equal halves (1221 -> 12, 12). Odd: back also holds the middle
        // digit, which pairs with itself (12321 -> 12, 123).
        return x == back || x == back / 10;
    }
};
