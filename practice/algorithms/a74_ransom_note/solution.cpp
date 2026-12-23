#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    bool canConstruct(string ransomNote, string magazine) {
        // A shortcut: a note longer than the magazine needs more letters than there are.
        if (ransomNote.size() > magazine.size()) return false;

        // Count the magazine once. The letters are a to z, so an array of 26 counts indexed by
        // ch - 'a' is the table. The {} starts every count at zero.
        array<int, 26> available{};
        for (char ch : magazine) available[ch - 'a']++;

        // Spend one copy for each letter of the note.
        for (char ch : ransomNote) {
            int& left = available[ch - 'a'];  // a reference: changing left changes the table
            if (left == 0) return false;      // every copy is used up
            left--;
        }

        // Every letter of the note found its own copy.
        return true;
    }
};
