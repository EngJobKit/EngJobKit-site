**Hint 1.** A brute force compares every pair of positions: `s[i] == s[j]` must be true exactly
when `t[i] == t[j]`. That's O(n²). What could you remember about the earlier positions instead of
looking back at all of them?

**Hint 2.** Walk both strings together and record, in a dict, which character of `t` each
character of `s` was paired with. If a character of `s` shows up again with a different partner,
the answer is `False`.

**Hint 3.** That check alone accepts `s = "dog"`, `t = "egg"`: every character of `s` keeps its
partner, yet o and g both become g. What's the same check from `t`'s side?

**Hint 4.** Keep two dicts, `s` to `t` and `t` to `s`. At each position, if either character
already has a partner and it isn't the other character, return `False`; otherwise record the pair
in both. If the walk finishes, return `True`.
