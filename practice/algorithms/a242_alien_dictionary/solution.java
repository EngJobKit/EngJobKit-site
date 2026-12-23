import java.util.*;

class Solution {
    public String alienOrder(String[] words) {
        // The letters are 'a' to 'z', so arrays indexed by letter stand in for maps and sets.
        // Every letter that appears is a node, even one no comparison mentions.
        boolean[] present = new boolean[26];
        for (String word : words) {
            for (char c : word.toCharArray()) present[c - 'a'] = true;
        }

        // before[a][b]: a must come before b, an arrow a -> b. The matrix ignores a fact that
        // several pairs repeat, so each arrow is counted once in missing.
        boolean[][] before = new boolean[26][26];
        int[] missing = new int[26]; // letters that must come first and aren't placed yet

        // Neighbouring words are enough: if every neighbouring pair is in order, so is the list.
        for (int i = 0; i + 1 < words.length; i++) {
            String first = words[i], second = words[i + 1];
            int len = Math.min(first.length(), second.length());
            int j = 0;
            while (j < len && first.charAt(j) == second.charAt(j)) j++;
            if (j == len) {
                // One word is a prefix of the other. The shorter one comes first in every
                // alphabet, so a word followed by its own proper prefix can't be sorted.
                if (first.length() > second.length()) return "";
                continue;
            }
            // The first difference is the only fact this pair gives.
            int a = first.charAt(j) - 'a', b = second.charAt(j) - 'a';
            if (!before[a][b]) {
                before[a][b] = true;
                missing[b]++;
            }
        }

        // Kahn's algorithm: place any letter with nothing left to wait for.
        int letters = 0;
        ArrayDeque<Integer> ready = new ArrayDeque<>();
        for (int c = 0; c < 26; c++) {
            if (!present[c]) continue;
            letters++;
            if (missing[c] == 0) ready.add(c);
        }
        StringBuilder order = new StringBuilder();
        while (!ready.isEmpty()) {
            int a = ready.poll();
            order.append((char) ('a' + a));
            for (int b = 0; b < 26; b++) {
                if (before[a][b] && --missing[b] == 0) ready.add(b);
            }
        }
        // A letter on a cycle always waits for another letter on it, so it is never placed.
        return order.length() == letters ? order.toString() : "";
    }
}
