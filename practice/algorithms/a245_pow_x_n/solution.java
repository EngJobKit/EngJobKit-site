import java.util.*;

class Solution {
    public double myPow(double x, int n) {
        // x^-n = (1/x)^n, so a negative power becomes a positive one. Copy n into a long first:
        // -n of the int -2^31 overflows and stays -2^31, but the long 2^31 fits.
        long m = n;
        if (m < 0) {
            x = 1 / x;
            m = -m;
        }

        // Fast exponentiation over the bits of n, lowest first: x^13 = x^8 * x^4 * x^1, because
        // 13 is 1101 in binary. power runs through x, x^2, x^4, ... by squaring, and each power
        // whose bit is set in n is multiplied into the result.
        double result = 1.0;
        double power = x;
        while (m > 0) {
            if ((m & 1) == 1) result *= power; // the brackets matter: == binds tighter than &
            power *= power;
            m >>= 1;
        }
        return result;
    }
}
