import java.util.*;

class Solution {
    public String gcdOfStrings(String str1, String str2) {
        // If some x divides both, str1 is x repeated a times and str2 is x repeated b times, so
        // both concatenations are x repeated a + b times. If they differ, no common divisor exists.
        // Compare with equals: == would compare object identity.
        if (!(str1 + str2).equals(str2 + str1)) return "";
        // Both strings are repeats of one block, and the longest common divisor is the prefix
        // whose length is the gcd of the two lengths.
        return str1.substring(0, gcd(str1.length(), str2.length()));
    }

    // Euclid's algorithm: gcd(a, b) = gcd(b, a mod b), and gcd(a, 0) = a.
    private int gcd(int a, int b) {
        while (b != 0) {
            int r = a % b;
            a = b;
            b = r;
        }
        return a;
    }
}
