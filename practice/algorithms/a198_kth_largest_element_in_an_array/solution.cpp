#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    int findKthLargest(vector<int>& nums, int k) {
        // Sorted ascending, the k-th largest value sits at index n - k. Quickselect finds the value
        // that belongs at that index without sorting the rest.
        vector<int> a = nums;  // partition a copy, so the caller's vector keeps its order
        int target = (int)a.size() - k;
        int lo = 0, hi = (int)a.size() - 1;  // the value for index target is in a[lo..hi]
        // A pseudo-random generator for the pivots. The fixed seed makes runs repeatable; seed it
        // from the clock if inputs could be crafted against it.
        mt19937 rng(20261222);

        while (true) {
            // A random pivot: a fixed choice makes sorted input split as badly as possible.
            int pivot = a[lo + (int)(rng() % (unsigned)(hi - lo + 1))];

            // Three-way partition of a[lo..hi] (the Dutch national flag):
            //   a[lo..lt-1] < pivot      a[lt..i-1] == pivot
            //   a[i..gt] not yet seen    a[gt+1..hi] > pivot
            // Keeping the equal values together makes an array of one repeated value a single pass.
            int lt = lo, i = lo, gt = hi;
            while (i <= gt) {
                if (a[i] < pivot) {
                    swap(a[lt++], a[i++]);
                } else if (a[i] > pivot) {
                    swap(a[i], a[gt--]);  // don't advance i: the value swapped in is unexamined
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
                return pivot;  // the target index is inside the block equal to the pivot
            }
        }
    }
};
