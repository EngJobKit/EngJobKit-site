**Hint 1.** Pick any letter. All of its copies have to sit in the same piece, so the piece holding
its first copy must stretch at least as far as its last copy.

**Hint 2.** So you'll need to know where each letter appears for the last time. One pass over the
string can record that in a table of 26 entries (or a dictionary).

**Hint 3.** The first piece starts at index 0 and must reach at least the last copy of `s[0]`.
Every letter you meet on the way can push that end further. When the scan reaches the end and
nothing has pushed it, you can cut there, and that's the earliest place you can cut.

**Hint 4.** Walk `i` from left to right with `end = max(end, last[s[i]])`. When `i == end`,
close the piece: its length is `end - start + 1`, and the next piece starts at `i + 1`. Cutting
as early as possible leaves the most room for more pieces.
