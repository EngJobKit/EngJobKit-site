class Solution:
    def isIsomorphic(self, s: str, t: str) -> bool:
        # Each character's partner so far, in both directions. s_to_t keeps every character of s
        # renamed the same way; t_to_s stops two characters of s from sharing one new name.
        s_to_t: dict[str, str] = {}
        t_to_s: dict[str, str] = {}
        for a, b in zip(s, t, strict=True):  # same length, so strict holds
            # s_to_t.get(a, b) is a's recorded partner, or b itself when a has none yet, so a
            # character seen for the first time always passes. The same goes for b.
            if s_to_t.get(a, b) != b or t_to_s.get(b, a) != a:
                return False  # a or b is already paired with a different character
            s_to_t[a] = b
            t_to_s[b] = a
        # Every pair agreed with both dicts: they describe one renaming that turns s into t.
        return True
