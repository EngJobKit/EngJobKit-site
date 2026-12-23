**Hint 1.** The order of the letters in either string doesn't matter, since the cut-out letters
can be rearranged. What does matter about each string?

**Hint 2.** Crossing each letter of the note off a copy of the magazine works, but each search
scans the magazine again: O(n · m). Can you learn everything you need about the magazine in one
pass?

**Hint 3.** The note can be built exactly when, for every letter, the note needs no more copies
of it than the magazine has. Count the magazine's letters in a dict (or an array of 26 counts).

**Hint 4.** Then walk the note and take one copy of each of its letters from the counts. If a
letter's count is already 0, return `False`. If the walk finishes, return `True`.
