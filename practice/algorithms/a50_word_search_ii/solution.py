class TrieNode:
    def __init__(self) -> None:
        self.children: dict[str, TrieNode] = {}  # letter -> the node one letter further on
        self.word: str | None = None  # the whole word, on the node where one ends


class Solution:
    def findWords(self, board: list[list[str]], words: list[str]) -> list[str]:
        rows, cols = len(board), len(board[0])
        root = self.build_trie(words)
        found: list[str] = []

        def explore(r: int, c: int, parent: TrieNode) -> None:
            """Step onto (r, c), whose letter is a child of `parent`, and walk on from there.

            The walk on the board and the walk down the trie move together: `parent` stands for
            the letters before this cell, and `node` for the letters including it."""
            letter = board[r][c]
            node = parent.children[letter]
            if node.word is not None:
                found.append(node.word)
                node.word = None  # found once is enough: don't report it again
            board[r][c] = "#"  # choose: in use, and "#" is never a child in the trie
            for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
                # Go on only where some word goes on. This one check stands in for comparing
                # the walk with every word that shares its beginning.
                if 0 <= nr < rows and 0 <= nc < cols and board[nr][nc] in node.children:
                    explore(nr, nc, node)
            board[r][c] = letter  # un-choose
            # Every word below this node has been found, so cut it off: later walks must not
            # come down here again. The parent may then be empty too, and is cut in its turn.
            if not node.children:
                del parent.children[letter]

        for r in range(rows):
            for c in range(cols):
                if board[r][c] in root.children:
                    explore(r, c, root)
        return found

    def build_trie(self, words: list[str]) -> TrieNode:
        """All the words in one trie: words with a common beginning share its nodes."""
        root = TrieNode()
        for word in words:
            node = root
            for letter in word:
                if letter not in node.children:
                    node.children[letter] = TrieNode()
                node = node.children[letter]
            node.word = word  # saves rebuilding the word from the walk when it's found
        return root
