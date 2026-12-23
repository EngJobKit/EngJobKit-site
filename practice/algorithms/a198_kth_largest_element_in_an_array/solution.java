import java.util.*;

class Solution {
    private final Random random = new Random();

    public int findKthLargest(int[] nums, int k) {
        // Sorted ascending, the k-th largest value sits at index n - k. Quickselect finds the value
        // that belongs at that index without sorting the rest.
        int[] a = nums.clone(); // partition a copy, so the caller's array keeps its order
        int target = a.length - k;
        int lo = 0, hi = a.length - 1; // the value for index target is somewhere in a[lo..hi]

        while (true) {
            // A random pivot: a fixed choice makes sorted input split as badly as possible.
            int pivot = a[lo + random.nextInt(hi - lo + 1)];

            // Three-way partition of a[lo..hi] (the Dutch national flag):
            //   a[lo..lt-1] < pivot      a[lt..i-1] == pivot
            //   a[i..gt] not yet seen    a[gt+1..hi] > pivot
            // Keeping the equal values together makes an array of one repeated value a single pass.
            int lt = lo, i = lo, gt = hi;
            while (i <= gt) {
                if (a[i] < pivot) {
                    swap(a, lt++, i++);
                } else if (a[i] > pivot) {
                    swap(a, i, gt--); // don't advance i: the value swapped in is unexamined
                } else {
                    i++;
                }
            }

            // Only the side holding the target index is followed: a loop, not recursion.
            if (target < lt) {
                hi = lt - 1;
            } else if (target > gt) {
                lo = gt + 1;
            } else {
                return pivot; // the target index is inside the block equal to the pivot
            }
        }
    }

    private static void swap(int[] a, int i, int j) {
        int t = a[i];
        a[i] = a[j];
        a[j] = t;
    }
}
