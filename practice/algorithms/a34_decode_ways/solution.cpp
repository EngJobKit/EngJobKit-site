#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    int numDecodings(string s) {
        // ways(i) = the number of ways to decode the suffix of s from index i. The next group is
        //   one digit:  s[i], valid for 1 to 9                -> ways(i + 1)
        //   two digits: s[i] and s[i + 1], valid for 10 to 26 -> ways(i + 2)
        // and the two choices give different decodings, so their counts add up. A group never
        // starts with 0, so ways(i) = 0 when s[i] is '0'. ways(n) = 1: nothing left to decode is
        // one complete decoding.
        //
        // Filling ways() from the end of the string to the front, each step reads only the next
        // two values, so two variables replace the table: O(n) time, O(1) space.
        //
        // Only the final answer is promised to fit in an int: for "0111...1" it is 0, but the
        // suffixes of 1s have huge counts. Overflowing an int is undefined behaviour, while
        // unsigned addition wraps around (modulo 2^32), and a final value that fits still comes
        // out exact.
        const int n = (int)s.size();
        unsigned after1 = 1, after2 = 0;  // ways(i + 1) and ways(i + 2), starting from ways(n) = 1
        for (int i = n - 1; i >= 0; i--) {
            unsigned here = 0;  // '0' alone isn't a letter, and "0x" isn't a code
            if (s[i] != '0') {
                here = after1;  // s[i] alone is a letter
                // The pair as a number. It is at least 10, because s[i] isn't '0' here (without
                // that check, "06" would read as 6 and be accepted).
                if (i + 1 < n && (s[i] - '0') * 10 + (s[i + 1] - '0') <= 26) {
                    here += after2;  // s[i] and s[i + 1] together are a letter too
                }
            }
            // Slide one position towards the front. after2 first: it needs the old after1.
            after2 = after1;
            after1 = here;
        }
        return (int)after1;  // ways(0): the whole string
    }
};
