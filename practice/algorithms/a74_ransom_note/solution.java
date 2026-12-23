import java.util.*;

class Solution {
    public boolean canConstruct(String ransomNote, String magazine) {
        // A shortcut: a note longer than the magazine needs more letters than there are.
        if (ransomNote.length() > magazine.length()) return false;

        // Count the magazine once. The letters are a to z, so an array of 26 counts indexed by
        // ch - 'a' is the table: no hashing and no boxing.
        int[] available = new int[26];
        for (int i = 0; i < magazine.length(); i++) {
            available[magazine.charAt(i) - 'a']++;
        }

        // Spend one copy for each letter of the note.
        for (int i = 0; i < ransomNote.length(); i++) {
            int slot = ransomNote.charAt(i) - 'a';
            if (available[slot] == 0) return false; // every copy is used up
            available[slot]--;
        }

        // Every letter of the note found its own copy.
        return true;
    }
}
