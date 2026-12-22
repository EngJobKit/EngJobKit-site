import java.util.*;

class Solution {
    // One step down, up, right and left.
    private static final int[][] STEPS = {{1, 0}, {-1, 0}, {0, 1}, {0, -1}};

    private static class TrieNode {
        final TrieNode[] children = new TrieNode[26];  // by letter; null where there's no edge
        int childCount;  // how many of them are in use, to see at once when none is left
        String word;     // the whole word, on the node where one ends; otherwise null

        TrieNode child(char letter) {
            // '#' marks a cell on the current walk. It is never a letter of a word.
            return letter == '#' ? null : children[letter - 'A'];
        }
    }

    public List<String> findWords(String[][] board, String[] words) {
        TrieNode root = buildTrie(words);
        // The letters as chars: quicker to compare and to mark than one String per cell.
        char[][] cells = new char[board.length][board[0].length];
        for (int r = 0; r < cells.length; r++) {
            for (int c = 0; c < cells[0].length; c++) cells[r][c] = board[r][c].charAt(0);
        }
        List<String> found = new ArrayList<>();
        for (int r = 0; r < cells.length; r++) {
            for (int c = 0; c < cells[0].length; c++) {
                if (root.child(cells[r][c]) != null) explore(cells, r, c, root, found);
            }
        }
        return found;
    }

    // Step onto (r, c), whose letter is a child of `parent`, and walk on from there. The walk on
    // the board and the walk down the trie move together: `parent` stands for the letters before
    // this cell, and `node` for the letters including it.
    private void explore(char[][] cells, int r, int c, TrieNode parent, List<String> found) {
        char letter = cells[r][c];
        TrieNode node = parent.child(letter);
        if (node.word != null) {
            found.add(node.word);
            node.word = null;  // found once is enough: don't report it again
        }
        cells[r][c] = '#';  // choose: this cell is in use for the rest of the walk
        for (int[] step : STEPS) {
            int nr = r + step[0], nc = c + step[1];
            boolean inside = nr >= 0 && nr < cells.length && nc >= 0 && nc < cells[0].length;
            // Go on only where some word goes on. This one check stands in for comparing the
            // walk with every word that shares its beginning.
            if (inside && node.child(cells[nr][nc]) != null) explore(cells, nr, nc, node, found);
        }
        cells[r][c] = letter;  // un-choose
        // Every word below this node has been found, so cut it off: later walks must not come
        // down here again. The parent may then be empty too, and is cut in its turn.
        if (node.childCount == 0) {
            parent.children[letter - 'A'] = null;
            parent.childCount--;
        }
    }

    // All the words in one trie: words with a common beginning share its nodes.
    private TrieNode buildTrie(String[] words) {
        TrieNode root = new TrieNode();
        for (String word : words) {
            TrieNode node = root;
            for (int i = 0; i < word.length(); i++) {
                int letter = word.charAt(i) - 'A';
                if (node.children[letter] == null) {
                    node.children[letter] = new TrieNode();
                    node.childCount++;
                }
                node = node.children[letter];
            }
            node.word = word;  // saves rebuilding the word from the walk when it's found
        }
        return root;
    }
}
