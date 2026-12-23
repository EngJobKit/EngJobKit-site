#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    vector<string> letterCombinations(string digits) {
        out.clear();
        path.clear();
        if (digits.empty()) return out;  // no digits, no strings (not {""})
        backtrack(digits, 0);
        return out;
    }

private:
    // The letters on each key, indexed by the digit itself (0 and 1 carry none).
    const vector<string> keys = {"", "", "abc", "def", "ghi", "jkl", "mno", "pqrs", "tuv", "wxyz"};
    vector<string> out;
    string path;  // the letters chosen so far, one per digit

    // Choose a letter for digit i, then for every digit after it.
    void backtrack(const string& digits, size_t i) {
        if (i == digits.size()) {
            out.push_back(path);  // one letter per digit: a finished string (copied)
            return;
        }
        for (char letter : keys[digits[i] - '0']) {
            path.push_back(letter);    // choose
            backtrack(digits, i + 1);  // explore: the remaining digits
            path.pop_back();           // un-choose
        }
    }
};
