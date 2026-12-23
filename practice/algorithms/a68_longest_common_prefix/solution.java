import java.util.*;

class Solution {
    public String longestCommonPrefix(String[] strs) {
        // The answer is a prefix of every string, so it is strs[0][0..j) for some j. Find j by
        // reading the strings column by column: column j belongs to the prefix only if every
        // string has a character at j and they are all the same.
        String first = strs[0];
        for (int j = 0; j < first.length(); j++) {
            char ch = first.charAt(j);
            for (int i = 1; i < strs.length; i++) {
                String word = strs[i];
                // Two ways the prefix ends: this word has run out (check that first, or charAt
                // throws), or it has a different character here.
                if (j == word.length() || word.charAt(j) != ch) return first.substring(0, j);
            }
        }
        // Every column of strs[0] matched in every string: all of strs[0] is the prefix.
        return first;
    }
}
