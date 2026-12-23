class Solution:
    def backspaceCompare(self, s: str, t: str) -> bool:
        # Compare the two final texts from their last letters backwards, without building them.
        # Read from the right, a letter's fate is already known: it survives unless a # after it
        # is still waiting to delete something.
        i, j = len(s) - 1, len(t) - 1
        while True:
            i = self._last_kept(s, i)  # the next surviving letter of each text, or -1
            j = self._last_kept(t, j)
            if i < 0 or j < 0:
                # One text has no letters left: they're equal only if the other has none either.
                return i < 0 and j < 0
            if s[i] != t[j]:
                return False
            i -= 1  # both survivors matched: step past them
            j -= 1

    def _last_kept(self, keys: str, k: int) -> int:
        """The index of the last letter at or before k that no backspace deletes, or -1."""
        skip = 0  # backspaces seen (to the right) that haven't deleted a letter yet
        while k >= 0:
            if keys[k] == "#":
                skip += 1
            elif skip > 0:
                skip -= 1  # a later # deletes this letter
            else:
                return k  # nothing deletes it: it's in the final text
            k -= 1
        return -1
