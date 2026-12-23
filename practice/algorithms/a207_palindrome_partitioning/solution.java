import java.util.*;

class Solution {
    public List<List<String>> partition(String s) {
        int n = s.length();
        // pal[i][j]: s[i..j], both ends included, is a palindrome. Its ends must match and its
        // inside (row i + 1) must be one too, so the rows are filled from the bottom up.
        boolean[][] pal = new boolean[n][n];
        for (int i = n - 1; i >= 0; i--) {
            for (int j = i; j < n; j++) {
                pal[i][j] = s.charAt(i) == s.charAt(j) && (j - i < 2 || pal[i + 1][j - 1]);
            }
        }
        List<List<String>> out = new ArrayList<>();
        backtrack(s, pal, 0, new ArrayList<>(), out);
        return out;
    }

    // Cut s from `start` on into palindromes in every way, after the pieces in `path`.
    private void backtrack(String s, boolean[][] pal, int start, List<String> path,
                           List<List<String>> out) {
        if (start == s.length()) {
            out.add(new ArrayList<>(path));  // the whole string is cut: record a copy
            return;
        }
        for (int end = start; end < s.length(); end++) {
            if (!pal[start][end]) continue;  // only a palindrome can be the next piece
            path.add(s.substring(start, end + 1));  // choose: substring's end is exclusive
            backtrack(s, pal, end + 1, path, out);  // explore: the rest of the string
            path.remove(path.size() - 1);           // un-choose, by index: the last piece
        }
    }
}
