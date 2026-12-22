import java.util.*;

class Solution {
    public Node cloneGraph(Node node) {
        // An empty graph has nothing to copy.
        if (node == null) return null;
        // Each original node -> its copy. This is the visited set (a node in here is copied, or
        // being copied) and the lookup for linking to copies made earlier. Node doesn't override
        // equals and hashCode, so the keys are compared by identity, and this works even if two
        // nodes shared a value.
        Map<Node, Node> copies = new HashMap<>();
        return copyOf(node, copies);
    }

    private Node copyOf(Node original, Map<Node, Node> copies) {
        Node existing = copies.get(original);
        if (existing != null) return existing;

        Node copy = new Node(original.val);
        // Record the copy BEFORE visiting the neighbours. Every edge goes both ways, so some
        // neighbour leads straight back here; it must find this copy rather than start another
        // (which would recurse forever).
        copies.put(original, copy);
        for (Node neighbor : original.neighbors) {
            // Same order as the original's list. copyOf returns the existing copy for a node
            // already seen, or copies it (and everything reachable from it) now.
            copy.neighbors.add(copyOf(neighbor, copies));
        }
        return copy;
    }
}
