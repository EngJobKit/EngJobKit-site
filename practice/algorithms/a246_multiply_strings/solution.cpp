#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    string multiply(string num1, string num2) {
        // Long multiplication on the digits. A 64-bit integer holds only 19 digits, and these
        // numbers have up to 200, so converting the strings wouldn't work anyway.
        // The product has at most m + n digits; slot k (from the left) is worth 10^(m+n-1-k).
        int m = num1.size(), n = num2.size();
        vector<int> slots(m + n, 0);

        // Digit i of num1 times digit j of num2 belongs in slot i + j + 1. A slot collects at most
        // 200 products of at most 81, so an int is plenty; the carrying happens afterwards.
        for (int i = 0; i < m; i++) {
            int a = num1[i] - '0';
            for (int j = 0; j < n; j++) {
                slots[i + j + 1] += a * (num2[j] - '0');
            }
        }

        // Carry from right to left, leaving one digit in each slot.
        int carry = 0;
        for (int k = m + n - 1; k >= 0; k--) {
            int total = slots[k] + carry;
            slots[k] = total % 10;
            carry = total / 10;
        }

        // Skip leading zeros, but keep the last slot so that a zero product is "0".
        int start = 0;
        while (start < m + n - 1 && slots[start] == 0) start++;
        string out;
        for (int k = start; k < m + n; k++) out += char('0' + slots[k]);
        return out;
    }
};
