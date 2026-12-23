#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    bool isHappy(int n) {
        // Each number points to the next, the sum of the squares of its digits: a linked list
        // that ends either at 1 (which points to itself) or in a loop without 1. Floyd's fast and
        // slow pointers find out which, with no set of seen numbers.
        int slow = n, fast = nextNumber(n);
        while (fast != 1 && slow != fast) {
            slow = nextNumber(slow);  // one step
            fast = nextNumber(nextNumber(fast));  // two steps
        }
        // A loop that contains 1 is just 1 itself, so meeting anywhere else means not happy.
        return fast == 1;
    }

private:
    // The sum of the squares of x's digits. At most 10 digits of 9: 810, so an int is plenty.
    int nextNumber(int x) {
        int total = 0;
        while (x > 0) {
            int digit = x % 10;
            total += digit * digit;
            x /= 10;
        }
        return total;
    }
};
