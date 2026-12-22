import java.util.*;

class Solution {
    public boolean isAnagram(String s, String t) {
        // Anagrams have the same letter counts. Different lengths can't, and checking that first
        // is also what makes the single table below enough.
        if (s.length() != t.length()) return false;

        // One table: +1 for each letter of s, then -1 for each letter of t. A map works for any
        // char (an array of 26 counts would only cover a to z).
        Map<Character, Integer> counts = new HashMap<>();
        for (char ch : s.toCharArray()) {
            counts.merge(ch, 1, Integer::sum);
        }
        for (char ch : t.toCharArray()) {
            int left = counts.getOrDefault(ch, 0);
            if (left == 0) return false; // t has more of ch than s does
            counts.put(ch, left - 1);
        }

        // The counts started out summing to s.length() and t took away t.length(), the same
        // number, without any count going below zero: so every count is exactly zero.
        return true;
    }
}
