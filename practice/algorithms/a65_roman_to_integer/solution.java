import java.util.*;

class Solution {
    public int romanToInt(String s) {
        int total = 0;
        for (int i = 0; i < s.length(); i++) {
            int v = value(s.charAt(i));
            // In a valid numeral the values never increase from left to right, except in the six
            // subtractive pairs (IV, IX, XL, XC, CD, CM), where a smaller symbol comes right before
            // a larger one. That smaller symbol counts negative: IX = -1 + 10 = 9.
            if (i + 1 < s.length() && v < value(s.charAt(i + 1))) {
                total -= v;
            } else {
                total += v; // the last symbol is always added: nothing follows it
            }
        }
        return total;
    }

    // Seven fixed keys: a switch needs no map and no boxing of chars and ints.
    private static int value(char ch) {
        switch (ch) {
            case 'I': return 1;
            case 'V': return 5;
            case 'X': return 10;
            case 'L': return 50;
            case 'C': return 100;
            case 'D': return 500;
            default: return 1000; // 'M'
        }
    }
}
