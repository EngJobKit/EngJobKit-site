import java.util.*;

class Solution {
    public List<List<Integer>> pathSum(TreeNode root, int targetSum) {
        List<List<Integer>> paths = new ArrayList<>();
        walk(root, targetSum, new ArrayList<>(), paths);
        return paths;
    }

    // path: the values from the root down to node's parent, shared by the whole walk.
    // remaining: what the path from node down to a leaf still has to add up to.
    private void walk(TreeNode node, int remaining, List<Integer> path, List<List<Integer>> paths) {
        if (node == null) return;
        path.add(node.val); // choose
        remaining -= node.val;
        if (node.left == null && node.right == null) {
            // Only a leaf ends a path. Save a copy: `path` keeps changing as the walk goes on.
            if (remaining == 0) paths.add(new ArrayList<>(path));
        } else {
            walk(node.left, remaining, path, paths);
            walk(node.right, remaining, path, paths);
        }
        // Undo before returning, so the parent's other child starts from the parent's path.
        // remove(int index) removes by position; remove(Object) would look for a value.
        path.remove(path.size() - 1);
    }
}
