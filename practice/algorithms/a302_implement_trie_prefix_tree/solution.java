import java.util.*;

class Trie {
    // One node per prefix. children[c] is the node one letter further down, or null where no
    // inserted word continues with that letter.
    private static class Node {
        final Node[] children = new Node[26];
        boolean isWord;  // true if an inserted word ends exactly here
    }

    private final Node root = new Node();  // the empty prefix, which every word starts with

    public Trie() {
    }

    public void insert(String word) {
        Node node = root;
        for (int i = 0; i < word.length(); i++) {
            int c = word.charAt(i) - 'a';
            // Follow the path earlier words made, and extend it where it stops.
            if (node.children[c] == null) node.children[c] = new Node();
            node = node.children[c];
        }
        node.isWord = true;
    }

    public boolean search(String word) {
        Node node = walk(word);
        // The path must end where a word ends, not just pass through on its way to a longer one.
        return node != null && node.isWord;
    }

    public boolean startsWith(String prefix) {
        // Every node lies on the path to some word's end, so reaching the node is enough.
        return walk(prefix) != null;
    }

    // The node for the prefix s, or null if no inserted word starts with s.
    private Node walk(String s) {
        Node node = root;
        for (int i = 0; i < s.length() && node != null; i++) node = node.children[s.charAt(i) - 'a'];
        return node;
    }
}
