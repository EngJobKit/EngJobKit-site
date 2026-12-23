import java.util.*;

class Solution {
    public int reverse(int x) {
        int rev = 0;
        while (x != 0) {
            // Pop the last digit. Java's % keeps the sign of x (-563 % 10 is -3) and / rounds
            // toward zero, so a negative x gives negative digits and rev stays negative too.
            // That avoids Math.abs, which can't make -2^31 positive.
            int digit = x % 10;
            x /= 10;
            // The push, rev * 10 + digit, must not overflow, so check first with values that
            // fit. MAX_VALUE is 2,147,483,647 and MIN_VALUE is -2,147,483,648.
            if (rev > Integer.MAX_VALUE / 10 || (rev == Integer.MAX_VALUE / 10 && digit > 7)) {
                return 0;
            }
            if (rev < Integer.MIN_VALUE / 10 || (rev == Integer.MIN_VALUE / 10 && digit < -8)) {
                return 0;
            }
            rev = rev * 10 + digit;
        }
        return rev;
    }
}
