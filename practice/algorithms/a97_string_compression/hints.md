**Hint 1.** Ignoring the in-place rule, this is easy: walk the groups, build the compressed form in
a new list, and copy it back. That uses O(n) extra space. How could you write the output into
`chars` while you are still reading it?

**Hint 2.** Use two indices: `read` finds the end of the current group, and `write` is where the
next output character goes. The output for a group is never longer than the group itself.

**Hint 3.** A group of length 1 writes 1 entry; a group of length c >= 2 writes 1 + (number of
digits of c) entries, which is at most c. So `write` never overtakes `read`, and you never
overwrite a character you haven't read yet.

**Hint 4.** For each group: remember its character and starting index, advance `read` past it,
write the character at `write`, and if the count is more than 1, write each digit of
`str(count)`. Return `write` at the end.
