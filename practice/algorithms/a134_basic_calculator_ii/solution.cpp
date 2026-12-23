#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    int calculate(string s) {
        // * and / bind tighter than + and -, so the expression is a sum of terms, and each term
        // is a run of numbers joined by * and /. Scan once, keeping the sum of the finished
        // terms and the term still open. long long, so no partial result can overflow.
        long long total = 0;  // the sum of the terms already finished
        long long term = 0;   // the term still open: * and / may change it, + and - finish it
        long long num = 0;    // the number being read, digit by digit
        char op = '+';        // the operator before num; the first number acts as if "+" came first
        s += '+';             // one more operator finishes the last number and the last term
        for (char c : s) {
            if (isdigit(static_cast<unsigned char>(c))) {
                num = num * 10 + (c - '0');
            } else if (c == '+' || c == '-' || c == '*' || c == '/') {
                // num is complete: apply the operator that came BEFORE it.
                switch (op) {
                    case '+': total += term; term = num; break;  // num starts the next term
                    case '-': total += term; term = -num; break;
                    case '*': term *= num; break;
                    default: term /= num;  // C++'s / already rounds toward zero: -9 / 2 == -4
                }
                op = c;
                num = 0;
            }
            // Spaces change nothing.
        }
        return static_cast<int>(total + term);
    }
};
