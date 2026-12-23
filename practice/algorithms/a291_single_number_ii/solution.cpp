#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    int singleNumber(vector<int>& nums) {
        uint32_t result = 0;  // unsigned, so setting bit 31 is plain bit work
        for (int bit = 0; bit < 32; bit++) {
            // How many numbers have this bit set? A value that appears three times adds 0 or 3
            // to the count, so the count modulo 3 is the single number's bit.
            int count = 0;
            for (int x : nums) {
                count += (static_cast<uint32_t>(x) >> bit) & 1;
            }
            if (count % 3 != 0) {
                result |= 1u << bit;
            }
        }
        // The same 32 bits read as a signed int: bit 31 set gives a negative answer.
        return static_cast<int>(result);
    }
};
