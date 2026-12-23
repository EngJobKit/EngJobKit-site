import java.util.*;

class Solution {
    public int ladderLength(String beginWord, String endWord, String[] wordList) {
        if (!Arrays.asList(wordList).contains(endWord)) return 0; // endWord must be listed
        int n = beginWord.length();

        // Two words differ in exactly one letter when they match the same pattern with a '*' in
        // that position: "cold" and "cord" both match "co*d". File every word under each of its
        // n patterns; a word's neighbors are then the other words in its n buckets.
        Map<String, List<String>> byPattern = new HashMap<>();
        for (String word : wordList) {
            for (int i = 0; i < n; i++) {
                byPattern.computeIfAbsent(pattern(word, i), k -> new ArrayList<>()).add(word);
            }
        }

        // Breadth-first search by levels: level k holds the words whose shortest ladder has k
        // words. A word is marked seen when first found, so it joins only the lowest level.
        Set<String> seen = new HashSet<>();
        seen.add(beginWord);
        List<String> level = new ArrayList<>(List.of(beginWord));
        int length = 1;
        while (!level.isEmpty()) {
            length++; // the words found now are one step further away
            List<String> nextLevel = new ArrayList<>();
            for (String word : level) {
                for (int i = 0; i < n; i++) {
                    // remove: once expanded, all of a bucket's words are seen, so it is never
                    // scanned again.
                    List<String> bucket = byPattern.remove(pattern(word, i));
                    if (bucket == null) continue;
                    for (String next : bucket) {
                        if (next.equals(endWord)) return length;
                        if (seen.add(next)) nextLevel.add(next);
                    }
                }
            }
            level = nextLevel;
        }
        return 0; // the levels ran out before reaching endWord: no ladder
    }

    // The word with position i replaced by '*'.
    private static String pattern(String word, int i) {
        char[] letters = word.toCharArray();
        letters[i] = '*';
        return new String(letters);
    }
}
