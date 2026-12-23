class TrieNode:
    def __init__(self) -> None:
        self.children: dict[str, TrieNode] = {}  # letter -> the node one letter further down
        self.is_word = False  # True if an added word ends exactly here


class WordDictionary:
    def __init__(self) -> None:
        self.root = TrieNode()  # the empty prefix

    def addWord(self, word: str) -> None:
        # An ordinary trie insert: follow the existing path and extend it where it stops.
        node = self.root
        for letter in word:
            if letter not in node.children:
                node.children[letter] = TrieNode()
            node = node.children[letter]
        node.is_word = True

    def search(self, word: str) -> bool:
        return self._match(self.root, word, 0)

    def _match(self, node: TrieNode, word: str, i: int) -> bool:
        """True if some added word below `node` spells out word[i:], with '.' matching any
        letter."""
        # A letter leaves no choice: follow its edge, in a loop, as a plain trie lookup does.
        while i < len(word) and word[i] != ".":
            node = node.children.get(word[i])
            if node is None:
                return False  # no added word continues this way
            i += 1
        if i == len(word):
            # Every character is used up. Only a word that ends here counts, not one that
            # merely passes through on its way to something longer.
            return node.is_word
        # word[i] is a dot, which may stand for any letter that has an edge here. Try each
        # child in turn; any() stops at the first that leads to a match. Recursion happens
        # only at dots, so it is never deeper than the number of dots plus one.
        return any(self._match(child, word, i + 1) for child in node.children.values())
