import java.util.*;

class Solution {
    private static class TrieNode {
        final TrieNode[] children = new TrieNode[26];  // by letter; null where there's no edge
        boolean isRoot;  // true if a dictionary root ends here
    }

    public String replaceWords(String[] dictionary, String sentence) {
        TrieNode trie = buildTrie(dictionary);
        // Each word is replaced on its own. The words are separated by single spaces.
        String[] words = sentence.split(" ");
        for (int i = 0; i < words.length; i++) words[i] = shorten(words[i], trie);
        return String.join(" ", words);
    }

    // All the roots in one trie: roots with a common beginning share its nodes.
    private TrieNode buildTrie(String[] roots) {
        TrieNode top = new TrieNode();  // stands for the empty prefix
        for (String root : roots) {
            TrieNode node = top;
            for (int i = 0; i < root.length(); i++) {
                int letter = root.charAt(i) - 'a';
                if (node.children[letter] == null) node.children[letter] = new TrieNode();
                node = node.children[letter];
            }
            node.isRoot = true;
        }
        return top;
    }

    // The shortest root that `word` starts with, or `word` itself if there is none.
    private String shorten(String word, TrieNode trie) {
        TrieNode node = trie;
        for (int i = 0; i < word.length(); i++) {
            node = node.children[word.charAt(i) - 'a'];
            if (node == null) return word;  // no root starts with these letters
            // The walk meets prefixes from short to long, so the first root is the shortest.
            // Stop here: a longer root further down must not replace it.
            if (node.isRoot) return word.substring(0, i + 1);
        }
        return word;  // the word ran out before any root was complete
    }
}
