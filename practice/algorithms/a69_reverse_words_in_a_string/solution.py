class Solution:
    def reverseWords(self, s: str) -> str:
        # Python strings are immutable, so work on a list of characters: it stands in for the
        # mutable string (or char array) that the in-place follow-up has in mind.
        chars = list(s)
        n = len(chars)

        # Step 1: reverse everything. The words are now in the right order, each spelled
        # backwards: "make it so" -> "os ti ekam".
        self.reverse(chars, 0, n - 1)

        # Step 2: copy each word forward to `write`, with exactly one space before every word
        # but the first, and reverse it back as soon as it is copied. `write` never passes
        # `read`, so nothing is overwritten before it has been read.
        write = read = 0
        while read < n:
            if chars[read] == " ":
                read += 1  # extra spaces are simply skipped
                continue
            if write > 0:
                chars[write] = " "  # the single separator before this word
                write += 1
            start = write
            while read < n and chars[read] != " ":
                chars[write] = chars[read]
                write += 1
                read += 1
            self.reverse(chars, start, write - 1)  # fix this word's spelling

        # Everything from `write` on is leftover characters.
        return "".join(chars[:write])

    def reverse(self, chars: list[str], lo: int, hi: int) -> None:
        # Two pointers from both ends, swapping until they meet.
        while lo < hi:
            chars[lo], chars[hi] = chars[hi], chars[lo]
            lo += 1
            hi -= 1
