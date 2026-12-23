#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    // Each string becomes its length, a '#', then the string itself: ["ab", ""] -> "2#ab0#".
    // The length says exactly how many bytes follow, so a string can contain anything ('#',
    // digits, even '\0', which std::string holds like any other byte) and nothing is escaped.
    string encode(const vector<string>& strs) {
        string out;
        for (const string& s : strs) {
            out += to_string(s.size());
            out += '#';
            out += s;
        }
        return out;
    }

    vector<string> decode(const string& s) {
        vector<string> strs;
        size_t i = 0;  // where the next length starts
        while (i < s.size()) {
            // A length is only digits: read them up to the '#' that ends it.
            size_t length = 0;
            while (s[i] != '#') length = length * 10 + (s[i++] - '0');
            i++;  // skip the '#'
            strs.push_back(s.substr(i, length));  // exactly length bytes, whatever they are
            i += length;  // jump past the data: it is never searched
        }
        return strs;
    }

    vector<string> roundTrip(vector<string>& strs) { return decode(encode(strs)); }
};
