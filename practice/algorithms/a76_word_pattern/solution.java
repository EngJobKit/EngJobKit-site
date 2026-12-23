import java.util.*;

class Solution {
    public boolean wordPattern(String pattern, String s) {
        // split takes a regular expression; a single space is a fine one here, because the words
        // are separated by exactly one space.
        String[] words = s.split(" ");
        // A one-to-one pairing needs as many words as letters.
        if (words.length != pattern.length()) return false;

        // Each letter's word and each word's letter so far. letterToWord keeps every copy of a
        // letter on the same word; wordToLetter stops two letters from sharing a word.
        Map<Character, String> letterToWord = new HashMap<>();
        Map<String, Character> wordToLetter = new HashMap<>();
        for (int i = 0; i < words.length; i++) {
            char letter = pattern.charAt(i);
            String word = words[i];
            // putIfAbsent records the pair if the key is new and returns the old value (or null).
            String oldWord = letterToWord.putIfAbsent(letter, word);
            Character oldLetter = wordToLetter.putIfAbsent(word, letter);
            // Compare strings with equals, never ==, which compares object identity.
            if (oldWord != null && !oldWord.equals(word)) return false;
            if (oldLetter != null && oldLetter != letter) return false; // unboxes to char
        }

        // Every pair agreed with both maps: a one-to-one correspondence.
        return true;
    }
}
