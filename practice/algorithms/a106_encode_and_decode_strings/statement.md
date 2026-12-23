Design a way to send a list of strings as one single string. Write two methods on `Solution`:

- `encode(self, strs: list[str]) -> str` turns the list into one string.
- `decode(self, s: str) -> list[str]` turns that string back into exactly the original list: the
  same strings, in the same order, empty strings included.

`decode` must work from the encoded string alone: don't keep anything on `self` (or in global
variables) between the two calls, and don't use a serialization library such as `json` or
`pickle`. Picture the two halves running on different machines.

The tests can only check the round trip. They call a third method, which must be exactly:

```python
def roundTrip(self, strs: list[str]) -> list[str]:
    return self.decode(self.encode(strs))
```

(In Java and C++, `roundTrip` calls `decode(encode(...))` the same way.) A `roundTrip` that
returns `strs` directly would pass the tests and teach nothing: the work is in `encode` and
`decode`.

The strings can contain **any characters**: letters, digits, punctuation such as `#`, `,`, `|`
and `"`, spaces, newlines, the NUL character and other control characters, and non-English text.
No character is guaranteed to be absent.

**Example 1**

```
Input:  strs = ["hello", "world"]
Output: ["hello", "world"]
```

For example, `encode` could produce `"5#hello5#world"`, and `decode` would read it back.

**Example 2**

```
Input:  strs = ["4#ab", "", "#", "12"]
Output: ["4#ab", "", "#", "12"]
```

The strings themselves contain digits and `#`, and one is empty. Whatever format you choose must
still tell where each string starts and ends.

**Example 3**

```
Input:  strs = []
Output: []
```

**Example 4**

```
Input:  strs = [""]
Output: [""]
```

A list holding one empty string is not the same as an empty list, and the two must encode
differently.

**Constraints**

- `0 <= len(strs) <= 200`
- `0 <= len(strs[i]) <= 200`
- `strs[i]` may contain any characters.
