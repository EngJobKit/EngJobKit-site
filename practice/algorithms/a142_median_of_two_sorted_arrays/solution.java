import java.util.*;

class Solution {
    public double findMedianSortedArrays(int[] nums1, int[] nums2) {
        // Search the shorter array, so j = half - i always stays inside the other one.
        if (nums1.length > nums2.length) return findMedianSortedArrays(nums2, nums1);
        int[] a = nums1, b = nums2;
        int m = a.length, n = b.length;
        int half = (m + n + 1) / 2; // the lower half's size: the first i of a, j = half - i of b

        // The first i that isn't "too few" (b[j - 1] > a[i]). The test reads yes, ..., no, ...,
        // and i = m is never too few. Inside the loop i < m and j >= 1, so no index falls off.
        int lo = 0, hi = m;
        while (lo < hi) {
            int i = lo + (hi - lo) / 2;
            int j = half - i;
            if (b[j - 1] > a[i]) {
                lo = i + 1; // too few from a
            } else {
                hi = i; // not too few: the answer is i or smaller
            }
        }
        int i = lo, j = half - lo;
        // That split is right. Values are within 10^6, so MIN_VALUE and MAX_VALUE are safe
        // stand-ins for minus and plus infinity at the ends.
        int leftMax = Math.max(i > 0 ? a[i - 1] : Integer.MIN_VALUE,
                               j > 0 ? b[j - 1] : Integer.MIN_VALUE);
        if ((m + n) % 2 == 1) return leftMax;
        int rightMin = Math.min(i < m ? a[i] : Integer.MAX_VALUE, j < n ? b[j] : Integer.MAX_VALUE);
        // Both halves are non-empty here. Divide by 2.0: int division would truncate 4.5 to 4.
        return ((long) leftMax + rightMin) / 2.0;
    }
}
