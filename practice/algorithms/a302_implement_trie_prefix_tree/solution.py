class TrieNode:
    def __init__(self) -> None:
        # letter -> the node one letter further down. Only letters that some inserted word
        # continues with have an entry, so a missing key means "no word goes this way".
        self.children: dict[str, TrieNode] = {}
        # True if an inserted word ends exactly here. Inserting "card" makes a node for "car"
        # on the way down; the flag is what tells that prefix apart from the word "car".
        self.is_word = False


class Trie:
    def __init__(self) -> None:
        # The root stands for the empty prefix, which every word starts with.
        self.root = TrieNode()

    def insert(self, word: str) -> None:
        node = self.root
        for letter in word:
            # Follow the path earlier words made, and extend it where it stops. Words with a
            # common beginning share those nodes.
            if letter not in node.children:
                node.children[letter] = TrieNode()
            node = node.children[letter]
        node.is_word = True  # inserting a word twice only sets the flag again

    def search(self, word: str) -> bool:
        node = self._walk(word)
        # The path must exist and end where a word ends, not just pass through on its way to
        # a longer word.
        return node is not None and node.is_word

    def startsWith(self, prefix: str) -> bool:
        # Nodes are only made by insert, on the way down to the end of a word, so every node
        # lies on some word's path. Reaching the prefix's node is enough.
        return self._walk(prefix) is not None

    def _walk(self, s: str) -> TrieNode | None:
        """The node for the prefix s, or None if no inserted word starts with s. One step per
        letter, however many words the trie holds."""
        node = self.root
        for letter in s:
            node = node.children.get(letter)
            if node is None:
                return None  # a missing edge: no word continues with this letter
        return node
