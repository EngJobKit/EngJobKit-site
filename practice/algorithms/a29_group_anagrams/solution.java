import java.util.*;

class Solution {
    public List<List<String>> groupAnagrams(String[] strs) {
        // Give every word a key that is the same exactly for its anagrams, then let a map do the
        // grouping in one pass: no word is ever compared with another word.
        Map<String, List<String>> groups = new HashMap<>();
        for (String word : strs) {
            // The key: how many times each letter a..z appears. Counting is O(word length),
            // cheaper than sorting the letters (O(m log m)), which would also make a valid key.
            int[] counts = new int[26];
            for (char ch : word.toCharArray()) counts[ch - 'a']++;
            // An int[] can't be the key itself: arrays hash and compare by identity, so equal
            // counts would land in different groups. Its text can: "[1, 0, 2, ...]". The commas
            // matter, because without them 11 then 1 and 1 then 11 would read the same.
            String key = Arrays.toString(counts);
            groups.computeIfAbsent(key, k -> new ArrayList<>()).add(word);
        }
        // Each map value is one complete group. A HashMap returns them in no particular order,
        // which this problem allows (a LinkedHashMap would keep the order of their first words).
        return new ArrayList<>(groups.values());
    }
}
