#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    int evalRPN(vector<string>& tokens) {
        // Values that are waiting for an operator. An operator always takes the two most recent
        // ones, so they live on a stack.
        vector<int> stack;  // a vector used as a stack: back() is the top
        for (const string& token : tokens) {
            // Compare whole strings: "-6" starts with '-' but is a number.
            bool isOperator = token == "+" || token == "-" || token == "*" || token == "/";
            if (!isOperator) {
                stack.push_back(stoi(token));
                continue;
            }
            // The top of the stack is the RIGHT operand: in "7 2 -" it is the 2, pushed last.
            int b = stack.back();
            stack.pop_back();
            int a = stack.back();
            stack.pop_back();
            switch (token[0]) {
                case '+': stack.push_back(a + b); break;
                case '-': stack.push_back(a - b); break;
                case '*': stack.push_back(a * b); break;
                default: stack.push_back(a / b);  // C++ int division truncates toward zero
            }
        }
        // A valid expression leaves exactly one value: the result.
        return stack.back();
    }
};
