class Solution:
    def encode(self, strs: list[str]) -> str:
        # Write each string as its length, a "#", then the string itself: ["ab", ""] becomes
        # "2#ab0#". The length tells the decoder exactly how many characters to take, so the
        # string can contain anything ("#" and digits included) and nothing needs escaping.
        # "".join builds the result in one pass; += in a loop can copy it over and over.
        return "".join(f"{len(s)}#{s}" for s in strs)

    def decode(self, s: str) -> list[str]:
        strs = []
        i = 0  # where the next length starts
        while i < len(s):
            # A length is only digits, so the first "#" from i ends it. Searching from i (not
            # from 0) matters: earlier strings may contain "#" too.
            j = s.index("#", i)
            length = int(s[i:j])
            # Take exactly `length` characters after the "#", whatever they are, then jump
            # straight past them to the next length: the data itself is never searched.
            strs.append(s[j + 1 : j + 1 + length])
            i = j + 1 + length
        return strs  # an empty string decodes to [], and "0#" to [""]

    def roundTrip(self, strs: list[str]) -> list[str]:
        return self.decode(self.encode(strs))
