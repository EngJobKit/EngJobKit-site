#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    bool isAnagram(string s, string t) {
        // Anagrams have the same letter counts. Different lengths can't, and checking that first
        // is also what makes the single table below enough.
        if (s.size() != t.size()) return false;

        // One table: +1 for each letter of s, then -1 for each letter of t. A map works for any
        // char (an array of 26 counts would only cover a to z).
        unordered_map<char, int> counts;
        for (char ch : s) counts[ch]++;  // [] inserts a missing key with the value 0
        for (char ch : t) {
            int& left = counts[ch];  // a reference: changing left changes the table
            if (left == 0) return false;  // t has more of ch than s does
            left--;
        }

        // The counts started out summing to s.size() and t took away t.size(), the same number,
        // without any count going below zero: so every count is exactly zero.
        return true;
    }
};
