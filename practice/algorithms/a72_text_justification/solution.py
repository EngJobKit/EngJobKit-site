class Solution:
    def fullJustify(self, words: list[str], maxWidth: int) -> list[str]:
        lines = []
        n = len(words)
        i = 0
        while i < n:
            # Phase 1, greedy packing: take words i..j-1 while they still fit with one space
            # between neighbours. `width` counts the letters plus those single spaces.
            j = i + 1
            width = len(words[i])
            while j < n and width + 1 + len(words[j]) <= maxWidth:  # + 1: the space before it
                width += 1 + len(words[j])
                j += 1
            # Phase 2: turn those words into one line of exactly maxWidth characters.
            lines.append(self.build_line(words[i:j], maxWidth, last=j == n))
            i = j
        return lines

    def build_line(self, line_words: list[str], maxWidth: int, last: bool) -> str:
        gaps = len(line_words) - 1
        if last or gaps == 0:
            # The last line, and any line with a single word, is left-justified: single spaces,
            # then pad the right end. Checking this first also means we never divide by 0 gaps.
            line = " ".join(line_words)
            return line + " " * (maxWidth - len(line))

        # Share the spaces as evenly as possible: every gap gets `each`, and the first `extra`
        # gaps (the leftmost ones) get one more. each * gaps + extra == spaces, so the line
        # comes out exactly maxWidth long.
        spaces = maxWidth - sum(len(w) for w in line_words)
        each, extra = divmod(spaces, gaps)
        parts = []
        for k, word in enumerate(line_words[:-1]):
            parts.append(word)
            parts.append(" " * (each + 1 if k < extra else each))
        parts.append(line_words[-1])  # no gap after the last word
        return "".join(parts)
