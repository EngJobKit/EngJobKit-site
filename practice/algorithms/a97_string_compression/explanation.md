## Understand the problem

This is run-length encoding: each run of equal characters becomes the character plus the run's
length, with the length left out for a run of 1 and spelled one digit per entry. The twist is
where the output goes: back into `chars`, over the input, using O(1) extra space. The method
returns the output length `k`, and anything after the first `k` entries is ignored.

| `chars` (as a string) | Compressed | `k` | Note |
|---|---|---|---|
| `xxyzzz` | `x2yz3` | 5 | a run of 1 gets no count |
| `q` | `q` | 1 | nothing to compress |
| `mmmmmmmmmmmmnn` | `m12n2` | 5 | 12 is two entries, `"1"` and `"2"` |
| `abcdef` | `abcdef` | 6 | no repeats: the output is the input |
| `aabaa` | `a2ba2` | 5 | the same character in two separate runs |
| `111223` | `13223` | 5 | digits are ordinary characters too |

Clarify: is a run of 1 written as `"a1"`? (No, just `"a"`.) What if compressing doesn't make the
list shorter? (Write it anyway; `"ab"` stays `"ab"`.)

## Brute force: build it elsewhere, then copy back

Ignoring the space limit, walk the runs, append each character and its count to a new list, then
copy that list into the front of `chars`:

```python
out = []
i = 0
while i < len(chars):
    j = i
    while j < len(chars) and chars[j] == chars[i]:
        j += 1
    out.append(chars[i])
    if j - i > 1:
        out.extend(str(j - i))
    i = j
chars[: len(out)] = out
return len(out)
```

That's O(n) time but **O(n) extra space**, which the problem rules out. Editing the list with
`del` and `insert` instead stays in place but shifts everything after each edit: **O(n²)** time.

The tests here check correctness only: with at most 2,000 characters every approach is fast, and
a test can't measure extra space. The interviewer will ask for O(1) space explicitly.

## The key insight: the output never catches up with the input

Use two indices over the same list: `read` scans the input run by run, and `write` marks where the
next output entry goes. Writing at `write` is safe as long as `write` never gets ahead of `read`,
because then every entry we overwrite has already been read.

And it never does, because a run's output is never longer than the run:

| Run length c | Output | Entries written |
|---|---|---|
| 1 | `a` | 1 |
| 2 | `a2` | 2 |
| 9 | `a9` | 2 |
| 10 | `a10` | 3 |
| 100 | `a100` | 4 |
| 2000 | `a2000` | 5 |

After each run, `read` has moved forward c places and `write` at most c, so `write <= read`
throughout. This is the same-direction [read and write pointers](#/algo/learn/patterns/two-pointers)
idea used to remove items from an array in place. Compressing `aaab` followed by twelve `c`s:

```array
label: chars
values: a a a b c c c c c c c c c c c c
pointers: write=0 read=0
caption: start: both pointers at 0
---
label: chars
values: a 3 a b c c c c c c c c c c c c
pointers: write=2 read=3
highlight: 0 1
caption: run of 3 a's: write a, 3. read has moved 3, write 2
---
label: chars
values: a 3 b b c c c c c c c c c c c c
pointers: write=3 read=4
highlight: 2
caption: run of 1 b: write b, no count
---
label: chars
values: a 3 b c 1 2 c c c c c c c c c c
pointers: write=6 read=16
highlight: 3 4 5
dim: 6..15
caption: run of 12 c's: write c, 1, 2. Return k = 6
```

The entries after index 5 are leftovers from the input; the caller ignores them.

## The solution

```solution
```

The inner `while` finds the end of the run, so the count is `read - start`, and the outer loop
picks up the next run exactly where the inner one stopped. Every character is read once.

`str(count)` makes a short temporary string, at most 4 digits for 2,000 characters, so the extra
space is O(1). To avoid even that, write the digits in reverse order (`count % 10`, then
`count //= 10`) and then reverse that small segment in place.

## Complexity

- **Time: O(n).** `read` moves forward over every character once, and `write` moves at most as
  far.
- **Space: O(1)** extra. Two indices and a counter; the output reuses the input's storage.

## Pitfalls and variations

- **Losing the last run.** The other common loop shape compares each character with the previous
  one and writes a run when it changes. Then the final run has no change after it, and must be
  written after the loop. Finding each run's end with an inner loop, as above, avoids that.
- **Writing the count as one entry.** `"12"` must be two entries, `"1"` and `"2"`.
- **Writing a count of 1.** `"a1"` is wrong; a single character stays bare.
- **Returning `len(chars)`.** The answer is `write`, the length of the compressed prefix. (The
  tests here can only read `chars` back, not the returned number, but an interviewer will check
  it.)
- **Comparing strings with `==` in Java.** The entries are `String`s here, so use `equals`.
  (With a `char[]`, the usual signature, `==` is right.)
- **Only compress when it helps** (a common variant): compute the compressed length first, in one
  read-only pass, and leave the input alone if it isn't shorter.
- **Decompression** can't be done front to back in place, because the output is longer than the
  input. Compute the final length first, then fill from the back, the same trick as merging two
  sorted arrays into the larger one. Decoding nested counts like `3[ab]` needs a stack.
- The loop that finds the end of each run is also the core of "Count and Say" and of finding the
  longest run of one character. Allowing a few characters in the run to differ turns that into
  [Longest Repeating Character Replacement](#/algo/problem/a32_longest_repeating_character_replacement),
  a sliding window.
