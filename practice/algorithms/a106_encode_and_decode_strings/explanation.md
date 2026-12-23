## Understand the problem

We need a format: a way to write any list of strings as one string so that the list can be
rebuilt exactly. The difficulty is in the word *any*. The strings can contain every character,
so whatever we use to mark the boundaries can also appear inside the data. The two halves must
agree on the format and nothing else, as if `encode` ran on one machine and `decode` on another.

Cases a format must keep apart:

- `["a,b", "c"]` and `["a", "b,c"]`: the same characters, different boundaries.
- `[]` and `[""]`: no strings, or one empty string.
- `["", ""]` and `[""]`: how many empty strings.
- Strings that contain the format's own markers, such as `"4#ab"` in Example 2.

## Brute force: join with a separator

```python
def encode(self, strs):
    return ",".join(strs)


def decode(self, s):
    return s.split(",")
```

It works until a string contains a comma:

```mermaid
flowchart LR
  A["['a,b', 'c']"] --> E["a,b,c"]:::bad
  B["['a', 'b,c']"] --> E
  C["['a', 'b', 'c']"] --> E
```

Three lists, one encoding: `decode` can't know which one was meant. Choosing a rarer separator
(`|`, a NUL character, character 257) only moves the problem, since the strings can contain any
character. The empty cases fail too: `",".join([])` and `",".join([""])` are both `""`. (And in
Java, `split` silently drops trailing empty strings, so `["a", ""]` comes back as `["a"]`.)

## Two ways out: escape the data, or count it

**Escaping** is what CSV files and string literals do. End every string with a separator, and
put a backslash before every separator or backslash that belongs to the data:

```python
def encode(self, strs):
    # Escape backslashes first, or the backslashes added for commas get doubled too.
    return "".join(s.replace("\\", "\\\\").replace(",", "\\,") + "," for s in strs)
```

The decoder reads character by character: a backslash means "take the next character
literally", and an unescaped comma ends a string. That's correct and O(n), but both halves have
to touch every character, and forgetting to escape the escape character (a string ending in `\`)
is a classic bug.

**Counting** is simpler: write each string's **length** in front of it. A decoder that knows the
next string has 4 characters takes the next 4, whatever they are, without looking at them. The
only new question is where the length ends, since 4 and 120 have different numbers of digits. End
it with `#`: a length contains only digits, so the first `#` after the start of a length is the
end of that length, no matter how many `#` the strings contain.

```
["4#ab", "", "#", "12"]   →   "4#" + "4#ab"  +  "0#" + ""  +  "1#" + "#"  +  "2#" + "12"
                          =   "4#4#ab0#1##2#12"
```

Decoding it, `i` at the start of a length and `j` at the `#` that ends it:

```array
label: s
values: 4 # 4 # a b 0 # 1 # # 2 # 1 2
pointers: i=0 j=1
highlight: 2..5
caption: length "4": take the next 4 characters, "4#ab", whatever they are
---
label: s
values: 4 # 4 # a b 0 # 1 # # 2 # 1 2
pointers: i=6 j=7
dim: 0..5
caption: length "0": take nothing, the empty string
---
label: s
values: 4 # 4 # a b 0 # 1 # # 2 # 1 2
pointers: i=8 j=9
dim: 0..7
highlight: 10
caption: length "1": take index 10, which happens to be "#"
---
label: s
values: 4 # 4 # a b 0 # 1 # # 2 # 1 2
pointers: i=11 j=12
dim: 0..10
highlight: 13 14
caption: length "2": take "12". Then i = 15, the end: four strings
```

The `#` inside `"4#ab"` and the lone `"#"` never confuse the decoder, because it never searches
the data: it only searches for `#` starting at a length, and jumps over each string by its
length.

## The solution

```solution
```

Why it's correct: `encode` writes, for each string, its length in digits, a `#`, and the string.
`decode` keeps the invariant that `i` is the start of a length. From there, the first `#` must be
the one `encode` wrote after the length (digits contain no `#`), so `int(s[i:j])` is the exact
length, the next `length` characters are exactly the string, and `j + 1 + length` is the start of
the next length. So it rebuilds the strings one by one, in order. An empty list encodes to `""`,
which decodes to `[]`, and `[""]` encodes to `"0#"`, which decodes to `[""]`.

## What the interviewer looks for in each half

**In `encode`:**

- A format that is unambiguous for *every* input, argued out loud: "a length is all digits, so
  the first `#` ends it". Picking a "character that never appears" gets the follow-up "what if it
  does?"
- Empty strings, `[]` versus `[""]`, and strings containing the format's own markers, all
  handled without special cases.
- Linear time: build with `"".join(...)` (Python), a `StringBuilder` (Java) or one growing
  `string` (C++), not by copying the whole result on every append.

**In `decode`:**

- It uses only the encoded string: no state saved on `self` by `encode`.
- It reads a length, takes exactly that many characters, and jumps: the data is never scanned or
  split.
- Linear time. Re-slicing the rest of the input after each string (`s = s[j + 1 + length:]`)
  copies it every time, O(n²) for many short strings; moving an index costs nothing.
- Bonus points for saying what happens on bad input (a length that runs past the end, a missing
  `#`) and how you'd detect it.

## Complexity

Write N for the total number of characters in all the strings and m for the number of strings.

- **Time: O(N + m)** for each half. `encode` writes every character once, plus a length of at most
  three digits and a `#` per string; `decode` reads each header once and copies each string once.
- **Space: O(N + m)** for the encoded string and the decoded list, which are the outputs.

## Pitfalls and variations

- **Searching for `#` from the start of the whole string** (`s.index("#")` instead of
  `s.index("#", i)`) finds a `#` from an earlier string's data.
- **Length without an end marker** (`"4ab"`): `["12abc"]` encodes to `"512abc"`, which reads as a
  length of 512. A fixed-width length (always 4 digits, or 4 bytes in binary) also works and needs
  no marker, as long as every length fits.
- **Units of length.** Python counts code points, Java counts UTF-16 units (an emoji is 2), and C++
  counts bytes. Each half agrees with itself here, but a real protocol between different languages
  must fix one: encode the text to bytes (UTF-8) and count bytes.
- **Escaping the separator but not the escape character**: `["a\\", "b"]` (a string ending in a
  backslash) breaks it.
- **`[]` versus `[""]`**: a format that writes nothing for an empty string can't count empty
  strings; the length prefix writes `"0#"`, so it can.
- **Real protocols use the same idea.** Netstrings (`5:hello,`), Redis's bulk strings
  (`$5\r\nhello\r\n`), HTTP chunked transfer encoding and Protocol Buffers' length-delimited
  fields all put the length first so the reader never has to scan the data.
- **Serialize and deserialize a tree** is the same exercise with structure: pick a format (a
  preorder walk with a marker for missing children), and prove that `deserialize(serialize(t))`
  gives back `t`. See [Binary Tree Level Order Traversal](#/algo/problem/a25_binary_tree_level_order_traversal)
  for the level-order notation the tests here use for trees.
