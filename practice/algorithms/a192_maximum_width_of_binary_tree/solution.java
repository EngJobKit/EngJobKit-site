import java.util.*;

class Solution {
    // A node and its position on its level, numbered as if the tree were complete.
    private record Slot(TreeNode node, long pos) {}

    public int widthOfBinaryTree(TreeNode root) {
        // Positions are numbered like a heap in an array: the children of position p are 2p and
        // 2p + 1. A level's width is its last position minus its first, plus one.
        int best = 0;
        List<Slot> level = new ArrayList<>();
        level.add(new Slot(root, 0)); // the tree has at least one node
        while (!level.isEmpty()) {
            long first = level.get(0).pos();
            long last = level.get(level.size() - 1).pos();
            // The problem promises every width fits in an int.
            best = Math.max(best, (int) (last - first + 1));
            List<Slot> next = new ArrayList<>();
            for (Slot s : level) {
                // Positions double on every level and would overflow a long after 63 levels.
                // Renumbering each level from 0 keeps them below twice the level's width,
                // under 2^32, which a long holds easily (an int would not: 2 * pos + 1 can
                // pass 2^31 even when the width doesn't).
                long pos = s.pos() - first;
                if (s.node().left != null) next.add(new Slot(s.node().left, 2 * pos));
                if (s.node().right != null) next.add(new Slot(s.node().right, 2 * pos + 1));
            }
            level = next;
        }
        return best;
    }
}
