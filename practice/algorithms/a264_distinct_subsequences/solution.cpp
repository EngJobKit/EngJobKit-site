#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    int numDistinct(string s, string t) {
        // ways[j] = the number of ways to spell t[0..j) with the letters of s seen so far.
        // Spelling the empty prefix takes nothing, so ways[0] = 1 throughout.
        //
        // The answer fits in an int, but ways[j] for a shorter prefix of t may not: with
        // s = 25 a's, a "b" and 974 more a's and t = 20 a's then "b", the answer is 53,130 while
        // ways[20] grows past 10^41, beyond even a long long. Signed overflow is undefined
        // behaviour, but unsigned arithmetic wraps around modulo 2^32 by definition, so every
        // entry stays right modulo 2^32, and the answer, which does fit, comes out exact.
        int n = t.size();
        vector<unsigned> ways(n + 1, 0);
        ways[0] = 1;
        for (char ch : s) {
            // Downwards, so ways[j - 1] still excludes this letter of s: each letter is used at
            // most once in each way.
            for (int j = n; j >= 1; j--) {
                if (t[j - 1] == ch) {
                    ways[j] += ways[j - 1];
                }
            }
        }
        return (int) ways[n];
    }
};
