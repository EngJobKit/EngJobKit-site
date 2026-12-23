## Understand the problem

The compressed string is a sequence of letters and groups, and a group is a count followed by a
compressed string in brackets. So groups can sit side by side (`2[a]3[b]`) or inside each other
(`2[x3[y]]`), and a group's text can have letters both before and after a group inside it
(`3[a2[b]c]` is `abbc` three times).

Example 2, from the inside out:

| Step | Text |
|---|---|
| start | `2[x3[y]]z` |
| expand `3[y]` | `2[xyyy]z` |
| expand `2[xyyy]` | `xyyyxyyyz` |

Edge cases to test:

- **Counts with several digits**: `12[c]`, and `300[...]` at the limit.
- **A count of 1**: `1[z]` is just `z`.
- **Letters outside every group**: `abc3[d]ef`, or no brackets at all.
- **Text after an inner group**: in `2[ab3[c]d]`, the `d` belongs to the outer group.

Worth asking in an interview: can a count be 0 (no), can the text contain digits (no), and how long
can the output get? Here it's at most 10^5, but compression can be extreme: `300[300[300[a]]]` is
15 characters and decodes to 27 million.

## Brute force: expand the innermost group, again and again

The first `]` closes the innermost group, whose `[` is the last one before it, and the count is the
run of digits just before that. Its text has no brackets, so expand it in place and repeat:

```python
while "[" in s:
    close = s.index("]")
    open_ = s.rindex("[", 0, close)
    start = open_
    while start > 0 and s[start - 1].isdigit():
        start -= 1
    s = s[:start] + int(s[start:open_]) * s[open_ + 1 : close] + s[close + 1 :]
```

Every expansion rebuilds the whole string, so with B groups and an output of length L this is
**O(B × L)**.

## The key insight: the last group opened closes first

A group can only be written out at its `]`: before that, its text isn't complete. And the group
that closes is always the one opened most recently, as with brackets in
[Valid Parentheses](#/algo/problem/a27_valid_parentheses). That's a
[stack](#/algo/learn/patterns/stacks-and-monotonic-stacks). At each `[`, push what the matching
`]` will need: the count, and some way to find the group's text.

### Version 1: push the text decoded so far

The usual answer pushes the text decoded before the group, plus its count, and starts an empty
string for the group's own text. At `]`, it pops them and glues the group on:

```python
stack = []  # (text decoded before this group, its count)
current, k = "", 0
for c in s:
    if c.isdigit():
        k = k * 10 + int(c)
    elif c == "[":
        stack.append((current, k))
        current, k = "", 0
    elif c == "]":
        before, times = stack.pop()
        current = before + current * times
    else:
        current += c
```

On `2[x3[y]]z`, the stack holds `("", 2)` and then `("x", 3)`. The first `]` makes
`"x" + "y" * 3 = "xyyy"`, the second `"" + "xyyy" * 2`, and the `z` is appended. This is a correct
and complete answer. Its one weakness is the copying: every `]` copies the group's text, and also
the `before` text, so a character can be copied once for every group around it. In
`1[1[1[...]]]`, the text is copied at every level even though nothing is repeated.

### Version 2: decode in place, push only where the group starts

There's a neater way. Write every letter straight into one output list. By the time a group's `]`
arrives, every group inside it has already been expanded, so the group's full text is sitting at
the end of the output, from the position where its `[` was. Push that position and the count, and
at `]` append `count - 1` more copies of the slice:

```array
label: opened
direction: vertical
values: 0,2 1,3
pointers: top=1
caption: (start, count) for each open "[": the inner group is on top
```

```array
label: out
values: x y
pointers: start=1
caption: after "2[x3[y": the inner group's text starts at position 1
---
label: out
values: x y y y
pointers: start=1
highlight: 1..3
caption: the first "]" pops (1, 3): out[1:] is "y", add it 2 more times
---
label: out
values: x y y y x y y y
pointers: start=0
highlight: 0..7
caption: the second "]" pops (0, 2): out[0:] is "xyyy", add it once more
---
label: out
values: x y y y x y y y z
caption: "z" goes straight to the end
```

## The solution

```solution
```

**Why it works.** Each pair on `opened` belongs to one open group: where its text starts in `out`
and how often it must appear. When the group's `]` arrives, the groups inside it have closed (they
opened later), so `out[start:]` is exactly the group's text, decoded once. Adding `times - 1`
copies leaves it decoded `times` times, which is the group's meaning. Letters outside every group
go straight to `out` and are never touched again.

What to watch for:

- **Multi-digit counts.** Build `k` digit by digit, and reset it to 0 once it's pushed, or the next
  count starts from the old one.
- **Text after an inner group** (`2[ab3[c]d]`) needs no special case: `d` lands in `out` after
  `ccc`, inside the outer group's slice.
- **Skip the copy when the count is 1.** Slicing would copy the text for nothing, and that is the
  one case where copying costs more than it adds.

## Complexity

Let n be `len(s)` and L the length of the output.

- **Time: O(n + L).** Each character of `s` is handled once. At a `]` with count k ≥ 2, the slice
  and the copies cost k × (text length), and they add (k - 1) × (text length) characters to the
  output: at least half of what they cost. So all the copying together is at most about 2L. That's
  an [amortized](#/algo/learn/complexity/amortized-analysis) argument: a single `]` can be
  expensive, but the total is bounded by how much the output grows.
- **Space: O(L)** for the output, plus O(depth) for the stack.

Version 1 is O(L × depth) in the worst case, because of the copying. With an output of at most
10^5, both versions are fast, and so is the brute force at this size: no time limit here can tell
them apart. An interviewer still expects the one-pass stack, and you score well if you can say
where version 1 copies and how version 2 avoids it.

## Pitfalls and variations

- **Reading one digit as the count.** `10[a]` becomes `0[a]` with a stray `1`.
- **Losing letters that follow an inner group.** Code that treats a group's text as "letters, then
  maybe a nested group" breaks on `3[a2[b]c]`.
- **String building in Java.** `result += c` in a loop copies the string every time, which is
  O(L²). Use a `StringBuilder`.
- **Recursion.** A recursive parser is just as natural: `decode(i)` reads letters and groups until
  it meets `]` or the end, and returns the text and the position where it stopped; a count calls it
  for the text inside the brackets. Each level of nesting is a stack frame, which is fine here (at
  most 1,000 deep) but can overflow on deeper input in Java or C++. The explicit stack has no such
  limit.

**Follow-up: don't build the output.** If an interviewer asks for only the character at position
`i` of a huge decoding, compute the lengths instead: the length of a group is its count times the
length of its text. Then walk down to the group that contains position `i`, reducing `i` modulo the
text's length at each repeat, without writing out anything.

**Follow-up: encode instead.** Finding the *shortest* encoding of a string is the reverse problem and
much harder. It's an interval dynamic program over substrings, which tries every split and every way
to write a substring as a repeated block.
