class Solution:
    def lengthOfLastWord(self, s: str) -> int:
        # Only the end of the string matters, so read it backwards: the last word is the first
        # word met from the right. No split, no copy of the string: O(1) extra space.
        i = len(s) - 1

        # Phase 1: skip the trailing spaces. There is at least one word, so a letter stops this
        # loop before i runs off the start.
        while s[i] == " ":
            i -= 1
        end = i  # the last character of the last word

        # Phase 2: walk left over the word, until a space or the start of the string. Test
        # i >= 0 first: in Python s[-1] is legal (it reads the last character), so a missing
        # check wouldn't stop the loop, it would wrap around.
        while i >= 0 and s[i] != " ":
            i -= 1

        # The word is s[i + 1 .. end], so its length is end - i (i may be -1 here).
        return end - i
