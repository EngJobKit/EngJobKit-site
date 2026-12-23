import java.util.*;

class WordDictionary {
    private static class Node {
        final Node[] children = new Node[26];  // by letter; null where no word continues
        boolean isWord;  // true if an added word ends exactly here
    }

    private final Node root = new Node();  // the empty prefix

    public WordDictionary() {
    }

    public void addWord(String word) {
        // An ordinary trie insert: follow the existing path and extend it where it stops.
        Node node = root;
        for (int i = 0; i < word.length(); i++) {
            int c = word.charAt(i) - 'a';
            if (node.children[c] == null) node.children[c] = new Node();
            node = node.children[c];
        }
        node.isWord = true;
    }

    public boolean search(String word) {
        return match(root, word, 0);
    }

    // True if some added word below `node` spells out word[i..], with '.' matching any letter.
    private boolean match(Node node, String word, int i) {
        // A letter leaves no choice: follow its edge, in a loop.
        while (i < word.length() && word.charAt(i) != '.') {
            node = node.children[word.charAt(i) - 'a'];
            if (node == null) return false;
            i++;
        }
        // Used up: only a word that ends here counts, not one passing through.
        if (i == word.length()) return node.isWord;
        // A dot: try every child, and stop at the first that leads to a match.
        for (Node child : node.children) {
            if (child != null && match(child, word, i + 1)) return true;
        }
        return false;
    }
}
