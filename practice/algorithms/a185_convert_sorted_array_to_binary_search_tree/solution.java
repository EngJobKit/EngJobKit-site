import java.util.*;

class Solution {
    public TreeNode sortedArrayToBST(int[] nums) {
        return build(nums, 0, nums.length - 1);
    }

    // A balanced BST of nums[lo..hi], both ends included.
    private TreeNode build(int[] nums, int lo, int hi) {
        if (lo > hi) return null; // an empty range is an empty subtree
        // The middle value is the root; the smaller values on its left and the larger ones on
        // its right make halves that differ in size by at most one. (lo + hi) / 2 can't
        // overflow here: both are at most 10^4.
        int mid = (lo + hi) / 2;
        TreeNode node = new TreeNode(nums[mid]);
        node.left = build(nums, lo, mid - 1);
        node.right = build(nums, mid + 1, hi);
        return node;
    }
}
