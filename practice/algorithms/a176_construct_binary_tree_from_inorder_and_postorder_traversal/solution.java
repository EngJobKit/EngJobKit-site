import java.util.*;

class Solution {
    private int[] postorder;
    // Where each value sits in inorder: the values are distinct, so a root's split point is
    // one lookup instead of a scan.
    private final Map<Integer, Integer> position = new HashMap<>();
    // Post-order read backwards is: node, whole right subtree, whole left subtree. build()
    // creates nodes in that order, so the next node is always postorder[nextRoot], with
    // nextRoot moving from the end towards the start.
    private int nextRoot;

    public TreeNode buildTree(int[] inorder, int[] postorder) {
        this.postorder = postorder;
        position.clear();
        for (int i = 0; i < inorder.length; i++) position.put(inorder[i], i);
        nextRoot = postorder.length - 1;
        return build(0, inorder.length - 1);
    }

    // Builds the subtree made of the values inorder[lo..hi] (inclusive).
    private TreeNode build(int lo, int hi) {
        if (lo > hi) return null;  // no values left: an empty subtree
        int value = postorder[nextRoot--];
        TreeNode node = new TreeNode(value);
        int mid = position.get(value);
        // Right first: postorder read backwards meets the right subtree before the left.
        node.right = build(mid + 1, hi);
        node.left = build(lo, mid - 1);
        return node;
    }
}
