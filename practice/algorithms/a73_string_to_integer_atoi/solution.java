import java.util.*;

class Solution {
    public int myAtoi(String s) {
        int n = s.length();
        int i = 0; // one index that only moves forward; check i < n before every read

        // Step 1: skip leading spaces (only ' ', not tabs or newlines).
        while (i < n && s.charAt(i) == ' ') i++;

        // Step 2: at most one sign.
        int sign = 1;
        if (i < n && (s.charAt(i) == '+' || s.charAt(i) == '-')) {
            if (s.charAt(i) == '-') sign = -1;
            i++;
        }

        // Step 3: digits. result is the magnitude; the sign is applied at the end.
        int result = 0;
        while (i < n && s.charAt(i) >= '0' && s.charAt(i) <= '9') {
            int d = s.charAt(i) - '0';
            // Would result * 10 + d pass Integer.MAX_VALUE? Check before updating, using only
            // values that fit in an int, because the update itself would overflow. A negative
            // magnitude past MAX_VALUE is at least 2^31, so MIN_VALUE is the answer (exact for
            // 2^31, clamped beyond it).
            if (result > (Integer.MAX_VALUE - d) / 10) {
                return sign == 1 ? Integer.MAX_VALUE : Integer.MIN_VALUE;
            }
            result = result * 10 + d;
            i++;
        }

        // Step 4: with no digits, result is still 0. Step 5 (clamping) happened in the loop.
        return sign * result;
    }
}
