#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    bool wordPattern(string pattern, string s) {
        // Split on whitespace: >> skips the spaces and reads one word at a time.
        vector<string> words;
        istringstream in(s);
        for (string w; in >> w;) words.push_back(w);
        // A one-to-one pairing needs as many words as letters.
        if (words.size() != pattern.size()) return false;

        // Each letter's word and each word's letter so far. letterToWord keeps every copy of a
        // letter on the same word; wordToLetter stops two letters from sharing a word.
        unordered_map<char, string> letterToWord;
        unordered_map<string, char> wordToLetter;
        for (size_t i = 0; i < words.size(); i++) {
            char letter = pattern[i];
            const string& word = words[i];
            // emplace inserts only if the key is new. Either way it returns {iterator, inserted},
            // and .first points at the entry now in the map: the old one if the key was there.
            auto toWord = letterToWord.emplace(letter, word).first;
            auto toLetter = wordToLetter.emplace(word, letter).first;
            if (toWord->second != word) return false;      // the letter has a different word
            if (toLetter->second != letter) return false;  // the word has a different letter
        }

        // Every pair agreed with both maps: a one-to-one correspondence.
        return true;
    }
};
