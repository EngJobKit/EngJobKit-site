import java.util.*;

class Solution {
    // The seven symbols plus the six subtractive pairs, from largest to smallest, as parallel
    // arrays (a HashMap would lose the order, which the greedy loop depends on).
    private static final int[] VALUES = {1000, 900, 500, 400, 100, 90, 50, 40, 10, 9, 5, 4, 1};
    private static final String[] SYMBOLS =
        {"M", "CM", "D", "CD", "C", "XC", "L", "XL", "X", "IX", "V", "IV", "I"};

    public String intToRoman(int num) {
        StringBuilder out = new StringBuilder(); // appending to a String would copy it each time
        for (int i = 0; i < VALUES.length; i++) {
            // Greedy: write the largest value that still fits, as often as it fits. Only M, C, X
            // and I can fit more than once (at most three times); each pair fits at most once.
            while (num >= VALUES[i]) {
                out.append(SYMBOLS[i]);
                num -= VALUES[i];
            }
        }
        return out.toString();
    }
}
