import java.util.*;

class Solution {
    // Pre-order values with '#' for every missing child, comma-separated:
    // [6, -3, 10, null, 7, 9] becomes "6,-3,#,7,#,#,10,9,#,#,#".
    public String serialize(TreeNode root) {
        StringBuilder out = new StringBuilder();
        write(root, out);
        return out.toString();
    }

    private void write(TreeNode node, StringBuilder out) {
        if (out.length() > 0) out.append(',');
        // The marker pins down the shape: without it [1, 2] and [1, null, 2] look the same.
        if (node == null) {
            out.append('#');
            return;
        }
        out.append(node.val);
        write(node.left, out);
        write(node.right, out);
    }

    private String[] tokens;
    private int next;

    public TreeNode deserialize(String data) {
        tokens = data.split(",");
        next = 0;
        return read();
    }

    // Consumes exactly one subtree's tokens, in the order write() produced them.
    private TreeNode read() {
        String token = tokens[next++];
        if (token.equals("#")) return null;
        TreeNode node = new TreeNode(Integer.parseInt(token));
        node.left = read();   // the left subtree was written first
        node.right = read();
        return node;
    }

    // What the tests call: they can only check that the tree comes back unchanged.
    public TreeNode roundTrip(TreeNode root) {
        return deserialize(serialize(root));
    }
}
