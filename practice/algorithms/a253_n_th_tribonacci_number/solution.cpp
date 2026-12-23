#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    int tribonacci(int n) {
        // T(k) = T(k - 1) + T(k - 2) + T(k - 3), starting from T(0) = 0, T(1) = 1, T(2) = 1.
        // Each value needs only the previous three, so three variables replace the table.
        if (n == 0) return 0;
        int a = 0, b = 1, c = 1;  // T(k - 3), T(k - 2), T(k - 1)
        for (int k = 3; k <= n; k++) {
            // T(37) is the last value that fits in an int; nothing past T(n) is computed.
            int next = a + b + c;
            a = b;
            b = c;
            c = next;
        }
        return c;  // T(n); for n = 1 or 2 the loop never runs
    }
};
