import java.util.*;

class Solution {
    public int calculate(String s) {
        // * and / bind tighter than + and -, so the expression is a sum of terms, and each term
        // is a run of numbers joined by * and /. Scan once, keeping the sum of the finished
        // terms and the term still open. long, so no partial result can overflow.
        long total = 0; // the sum of the terms already finished
        long term = 0;  // the term still open: * and / may change it, + and - finish it
        long num = 0;   // the number being read, digit by digit
        char op = '+';  // the operator before num; the first number behaves as if "+" came first
        int n = s.length();
        for (int i = 0; i <= n; i++) {
            // Position n acts as one more '+': it finishes the last number and the last term.
            char c = i < n ? s.charAt(i) : '+';
            if (c >= '0' && c <= '9') {
                num = num * 10 + (c - '0');
            } else if (c == '+' || c == '-' || c == '*' || c == '/') {
                // num is complete: apply the operator that came BEFORE it.
                switch (op) {
                    case '+': total += term; term = num; break;  // num starts the next term
                    case '-': total += term; term = -num; break;
                    case '*': term *= num; break;
                    default: term /= num; // Java's / already rounds toward zero: -9 / 2 == -4
                }
                op = c;
                num = 0;
            }
            // Spaces change nothing.
        }
        return (int) (total + term);
    }
}
