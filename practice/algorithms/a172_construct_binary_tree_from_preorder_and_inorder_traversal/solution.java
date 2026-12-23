import java.util.*;

class Solution {
    private int[] preorder;
    // Where each value sits in inorder: the values are distinct, so a root's split point is
    // one lookup instead of a scan.
    private final Map<Integer, Integer> position = new HashMap<>();
    // Pre-order lists a node, then its whole left subtree, then its whole right subtree. build()
    // creates nodes in that same order, so the next node is always preorder[nextRoot].
    private int nextRoot;

    public TreeNode buildTree(int[] preorder, int[] inorder) {
        this.preorder = preorder;
        position.clear();
        for (int i = 0; i < inorder.length; i++) position.put(inorder[i], i);
        nextRoot = 0;
        return build(0, inorder.length - 1);
    }

    // Builds the subtree made of the values inorder[lo..hi] (inclusive).
    private TreeNode build(int lo, int hi) {
        if (lo > hi) return null;  // no values left: an empty subtree
        int value = preorder[nextRoot++];
        TreeNode node = new TreeNode(value);
        int mid = position.get(value);
        // Left first: pre-order lists the whole left subtree before the right one.
        node.left = build(lo, mid - 1);
        node.right = build(mid + 1, hi);
        return node;
    }
}
