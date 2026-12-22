#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    bool isValid(string s) {
        // Each closing bracket must close the most recently opened bracket that is still open:
        // last in, first out, so the open brackets go on a stack.
        // Closing bracket -> the opener it closes.
        const unordered_map<char, char> opener = {{')', '('}, {']', '['}, {'}', '{'}};
        stack<char> open;
        for (char c : s) {
            auto it = opener.find(c);
            if (it != opener.end()) {  // a closing bracket
                // Check for an empty stack first: top() and pop() on an empty stack are undefined
                // behaviour, not an error you can rely on seeing (input ")").
                if (open.empty() || open.top() != it->second) return false;
                open.pop();  // pop() returns nothing, so the value is read with top() first
            } else {
                open.push(c);  // an opening bracket waits for its partner
            }
        }
        // Openers left on the stack were never closed (input "((").
        return open.empty();
    }
};
