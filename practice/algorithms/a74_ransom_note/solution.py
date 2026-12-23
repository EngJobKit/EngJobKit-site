class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        # A shortcut: a note longer than the magazine needs more letters than there are.
        if len(ransomNote) > len(magazine):
            return False

        # Count the magazine once: how many copies of each letter can be cut out. A dict works
        # for any characters (an array of 26 counts would cover only a to z).
        available: dict[str, int] = {}
        for ch in magazine:
            available[ch] = available.get(ch, 0) + 1

        # Spend one copy for each letter of the note.
        for ch in ransomNote:
            left = available.get(ch, 0)
            if left == 0:
                return False  # every copy of ch is used up: the note needs more than there are
            available[ch] = left - 1

        # Every letter of the note found its own copy.
        return True
