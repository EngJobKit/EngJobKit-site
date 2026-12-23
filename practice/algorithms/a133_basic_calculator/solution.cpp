#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    int calculate(string s) {
        // With only + and -, an expression is a sum of signed terms, and a parenthesized group
        // is one more term. On '(' we put the outer sum aside on a stack and start a fresh one;
        // on ')' we fold the group's value back into the sum we put aside.
        // long long, so that no partial sum can overflow before the final conversion.
        long long result = 0;  // the sum of the terms finished so far, at the current level
        long long sign = 1;    // the sign in front of the term being read: +1 or -1
        long long num = 0;     // the number being read, digit by digit
        vector<long long> stack;  // at each '(': the outer result, then the sign before the group
        for (char c : s) {
            if (isdigit(static_cast<unsigned char>(c))) {
                num = num * 10 + (c - '0');  // a number can have several digits
            } else if (c == '+' || c == '-') {
                result += sign * num;  // the operator ends the number before it
                num = 0;
                sign = c == '+' ? 1 : -1;
            } else if (c == '(') {
                // Pause the outer sum. In "-(" the result so far is 0 and the sign is -1,
                // exactly as if it read "0 - (", so a unary minus needs no special case.
                stack.push_back(result);
                stack.push_back(sign);
                result = 0;
                sign = 1;
            } else if (c == ')') {
                result += sign * num;  // finish the group's last term
                num = 0;
                long long signBefore = stack.back();
                stack.pop_back();
                long long outer = stack.back();
                stack.pop_back();
                result = outer + signBefore * result;  // outer sum +/- the group's value
            }
            // A space separates tokens but changes nothing.
        }
        return static_cast<int>(result + sign * num);  // the last number has no operator after it
    }
};
