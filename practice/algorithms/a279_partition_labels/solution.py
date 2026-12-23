class Solution:
    def partitionLabels(self, s: str) -> list[int]:
        # Where each letter appears for the last time. Later occurrences overwrite earlier
        # ones, so after the loop each letter maps to its last index.
        last = {ch: i for i, ch in enumerate(s)}
        sizes = []
        start = end = 0  # the current piece starts at `start` and must reach at least `end`
        for i, ch in enumerate(s):
            # This letter's copies must all be in the current piece, so it reaches at least
            # as far as this letter's last copy.
            end = max(end, last[ch])
            if i == end:
                # Every letter seen since `start` has its last copy at or before i, so no
                # letter crosses a cut here. It's also the earliest cut that works, which
                # leaves the most string for later pieces.
                sizes.append(end - start + 1)
                start = i + 1
        return sizes
