class Solution:
    def decodeString(self, s: str) -> str:
        # Decode everything into one output list. A group's text is complete only at its "]",
        # and by then every group inside it has already been written out in full. So at "["
        # remember where the group's text starts and how many times to write it; at "]" the
        # text is out[start:], which is there once already: add k - 1 more copies.
        out: list[str] = []  # the decoded characters so far
        opened: list[tuple[int, int]] = []  # for each open "[": (start in out, count k)
        k = 0  # the count being read, digit by digit ("12[" has two digits)
        for c in s:
            if c.isdigit():
                k = k * 10 + int(c)
            elif c == "[":
                opened.append((len(out), k))
                k = 0  # ready for the next count
            elif c == "]":
                start, times = opened.pop()  # the last group opened is the first to close
                if times > 1:  # a count of 1 leaves the text as it is: nothing to copy
                    out.extend(out[start:] * (times - 1))
            else:
                out.append(c)  # a letter goes straight to the output
        return "".join(out)
