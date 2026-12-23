import java.util.*;

class Solution {
    public int[] plusOne(int[] digits) {
        // Add 1 at the last digit and carry to the left: trailing 9s become 0, and the first
        // digit below 9 (from the right) goes up by 1. Changes digits in place.
        for (int i = digits.length - 1; i >= 0; i--) {
            if (digits[i] < 9) {
                digits[i]++; // no carry out of this digit: the rest stays as it is
                return digits;
            }
            digits[i] = 0; // 9 + 1 = 10: write 0, carry 1 to the left
        }
        // Every digit was 9: the answer is 1 followed by zeros, one digit longer. A new int
        // array starts as all zeros, so only the leading 1 needs writing.
        int[] longer = new int[digits.length + 1];
        longer[0] = 1;
        return longer;
    }
}
