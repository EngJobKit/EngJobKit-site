#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    int strStr(string haystack, string needle) {
        // Knuth-Morris-Pratt: scan haystack once, never moving back. j counts how many characters
        // of needle match the text ending at haystack[i]. Signed ints throughout, so no size_t
        // subtraction can wrap around.
        int n = haystack.size(), m = needle.size();
        vector<int> lps = prefixTable(needle);
        int j = 0;
        for (int i = 0; i < n; i++) {
            // Mismatch after a partial match: the text just matched is needle[0..j), so the
            // longest shorter match still alive is its longest border, lps[j - 1].
            while (j > 0 && haystack[i] != needle[j]) j = lps[j - 1];
            if (haystack[i] == needle[j]) j++;
            if (j == m) return i - m + 1;  // the match ends at i
        }
        return -1;
    }

private:
    // lps[k] is the length of the longest proper prefix of needle[0..k] that is also a suffix of
    // it. Built with the same loop as the search, matching needle against itself.
    static vector<int> prefixTable(const string& needle) {
        int m = needle.size();
        vector<int> lps(m, 0);
        int length = 0;  // the border of the prefix before k
        for (int k = 1; k < m; k++) {
            while (length > 0 && needle[k] != needle[length]) length = lps[length - 1];
            if (needle[k] == needle[length]) length++;
            lps[k] = length;
        }
        return lps;
    }
};
