import java.util.*;

class Solution {
    public int[] distanceK(TreeNode root, int target, int k) {
        // A node's neighbours are its children and its parent, but a TreeNode only links down.
        // Step 1: record every node's parent (BFS from the root), which makes the tree an
        // undirected graph, and find the node holding target. TreeNode doesn't override
        // equals or hashCode, so the map compares nodes by identity, which is what we want.
        Map<TreeNode, TreeNode> parent = new HashMap<>();
        TreeNode start = root;
        Deque<TreeNode> queue = new ArrayDeque<>();
        queue.add(root);
        while (!queue.isEmpty()) {
            TreeNode node = queue.poll();
            if (node.val == target) start = node;
            for (TreeNode child : new TreeNode[] {node.left, node.right}) {
                if (child != null) {
                    parent.put(child, node);
                    queue.add(child);
                }
            }
        }

        // Step 2: BFS from the target, one ring per round. After round d, `level` holds the
        // nodes exactly d edges away. `seen` keeps the search from stepping back where it came
        // from.
        Set<TreeNode> seen = new HashSet<>();
        seen.add(start);
        List<TreeNode> level = new ArrayList<>(List.of(start));
        for (int d = 0; d < k && !level.isEmpty(); d++) {
            List<TreeNode> next = new ArrayList<>();
            for (TreeNode node : level) {
                // parent.get(root) is null, like a missing child.
                for (TreeNode nb : new TreeNode[] {node.left, node.right, parent.get(node)}) {
                    if (nb != null && seen.add(nb)) next.add(nb); // add() is false if seen
                }
            }
            level = next;
        }
        int[] out = new int[level.size()];
        for (int i = 0; i < out.length; i++) out[i] = level.get(i).val;
        return out;
    }
}
