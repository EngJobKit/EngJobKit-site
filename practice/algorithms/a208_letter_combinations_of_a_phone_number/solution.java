import java.util.*;

class Solution {
    // The letters on each key, indexed by the digit itself (0 and 1 carry none).
    private static final String[] KEYS =
        {"", "", "abc", "def", "ghi", "jkl", "mno", "pqrs", "tuv", "wxyz"};

    public List<String> letterCombinations(String digits) {
        List<String> out = new ArrayList<>();
        if (digits.isEmpty()) return out;  // no digits, no strings (not [""])
        backtrack(digits, 0, new StringBuilder(), out);
        return out;
    }

    // Choose a letter for digit i, then for every digit after it.
    private void backtrack(String digits, int i, StringBuilder path, List<String> out) {
        if (i == digits.length()) {
            out.add(path.toString());  // one letter per digit: a finished string
            return;
        }
        for (char letter : KEYS[digits.charAt(i) - '0'].toCharArray()) {
            path.append(letter);                   // choose
            backtrack(digits, i + 1, path, out);   // explore: the remaining digits
            path.setLength(path.length() - 1);     // un-choose: drop the last letter
        }
    }
}
