import java.util.*;

class Solution {
    public int rangeBitwiseAnd(int left, int right) {
        // The answer is the binary prefix that left and right have in common, followed by zeros.
        // Every number in between starts with that prefix too, so those bits survive the AND.
        // Below it, the range runs through some "prefix 0 111...1" and the next number,
        // "prefix 1 000...0": every lower bit is 0 in one of the two, so it ANDs to 0.
        int shift = 0;
        while (left != right) {
            // Drop the last bit of both until only the shared prefix is left. Both are
            // non-negative, so >> and >>> agree.
            left >>= 1;
            right >>= 1;
            shift++;
        }
        // Put the prefix back where it was, with zeros in the bits we dropped. The result is at
        // most right, so it can't overflow.
        return left << shift;
    }
}
