import java.util.*;

class Solution {
    public String largestNumber(int[] nums) {
        // Work with the digits as text: the answer can be far too long for a long.
        String[] pieces = new String[nums.length];
        for (int i = 0; i < nums.length; i++) pieces[i] = String.valueOf(nums[i]);

        // a goes before b when a + b is the larger number. Both concatenations have the same
        // length, so String.compareTo compares them as numbers. Comparing (b + a) with (a + b)
        // puts the better piece first; the rule is transitive, so sorting by it is safe.
        Arrays.sort(pieces, (a, b) -> (b + a).compareTo(a + b));

        // Sorted best first: if the first piece is "0", they all are, and the answer is "0".
        if (pieces[0].equals("0")) return "0";
        StringBuilder out = new StringBuilder();
        for (String p : pieces) out.append(p);
        return out.toString();
    }
}
