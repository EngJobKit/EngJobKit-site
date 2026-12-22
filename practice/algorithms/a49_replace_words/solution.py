class TrieNode:
    def __init__(self) -> None:
        self.children: dict[str, TrieNode] = {}  # letter -> the node one letter further on
        self.is_root = False  # True if a dictionary root ends here


class Solution:
    def replaceWords(self, dictionary: list[str], sentence: str) -> str:
        trie = self.build_trie(dictionary)
        # Each word is replaced on its own. The words are separated by single spaces.
        return " ".join(self.shorten(word, trie) for word in sentence.split(" "))

    def build_trie(self, roots: list[str]) -> TrieNode:
        """All the roots in one trie: roots with a common beginning share its nodes."""
        top = TrieNode()  # stands for the empty prefix
        for root in roots:
            node = top
            for letter in root:
                if letter not in node.children:
                    node.children[letter] = TrieNode()
                node = node.children[letter]
            node.is_root = True
        return top

    def shorten(self, word: str, trie: TrieNode) -> str:
        """The shortest root that `word` starts with, or `word` itself if there is none."""
        node = trie
        for i, letter in enumerate(word):
            if letter not in node.children:
                return word  # no root starts with word[: i + 1], so no root fits
            node = node.children[letter]
            if node.is_root:
                # The walk meets prefixes from short to long, so the first root is the
                # shortest. Stop here: a longer root further down must not replace it.
                return word[: i + 1]
        return word  # the word ran out before any root was complete
