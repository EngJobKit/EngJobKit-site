## Understand the problem

Every spell is paired with every potion, and for each spell we count the pairs whose product
reaches `success`. The grid in the statement shows Example 1: one row per spell, one column per
potion, and the answer is the number of highlighted cells in each row.

Cases to say out loud:

- **A product exactly equal to `success` counts** ("at least"): 9 × 2 = 18 in Example 2.
- **No potion works** for a weak spell (spell 1 in Example 1), and **every potion works** for a
  strong one (spell 9 in Example 2).
- **Repeated strengths** among the potions or the spells: each potion still counts once per
  spell, and equal spells get equal counts.
- **Big products**: 10^5 × 10^5 = 10^10 overflows a 32-bit int (Example 3), and `success` itself
  can be 10^10.
- **The output keeps the spells' order**, even if you rearrange things to compute it.

## Brute force: every pair

```python
return [sum(1 for p in potions if s * p >= success) for s in spells]
```

**O(n · m)** time. With 10^5 spells and 10^5 potions that's 10^10 products, which no language
finishes in time; the [input size](#/algo/learn/complexity/input-size-tells-you-the-target) asks
for about O(n log n). The large tests here have up to 8,000 of each, 64 million products, and a
500 ms limit.

## The key insight: each spell needs a minimum potion

Fix a spell of strength `s`. A potion `p` works when `s * p >= success`, that is, when
`p >= success / s`. So each spell has a **minimum potion strength**, the threshold
`need = ceil(success / s)`, and every potion at least that strong works. Nothing else about the
potion matters.

If the potions are **sorted**, the potions that work are a suffix: everything from the first one
that reaches `need` to the end. Finding the first potion that reaches `need` is the boundary
search from [Search Insert Position](#/algo/problem/a143_search_insert_position) (Python's
`bisect_left`), and the count is `m` minus that index.

Example 1, with the potions sorted to `[1, 2, 3, 4, 6]` and `success = 10`:

```array
label: potions
values: 1 2 3 4 6
pointers: first=4
highlight: 4
caption: spell 2: need ceil(10 / 2) = 5. First potion >= 5 is at index 4: 5 - 4 = 1
---
label: potions
values: 1 2 3 4 6
pointers: first=1
highlight: 1..4
caption: spell 5: need ceil(10 / 5) = 2. First >= 2 is at index 1: 5 - 1 = 4
---
label: potions
values: 1 2 3 4 6
pointers: first=5
caption: spell 1: need 10. No potion reaches it, first = 5: 5 - 5 = 0
```

Sorting costs O(m log m) once, and then each spell is a single O(log m) search, instead of a pass
over all `m` potions. The spells don't need sorting: each is answered on its own, in its own
position of the output.

**Computing the threshold.** `ceil(success / s)` in integers is `(success + s - 1) // s`: adding
`s - 1` pushes any remainder up to the next multiple of `s`, and an exact multiple stays put. Avoid
`math.ceil(success / s)`: `/` is float division, and floats are the wrong tool for exact integer
thresholds. (You can also skip the division and binary-search with the test
`s * potions[mid] >= success` directly.)

## The solution

```solution
```

**Why it's correct.** For a spell `s`, a potion works exactly when it is at least `need`. The
sorted potions below index `first` are all smaller than `need`, and every one from `first` on is at
least `need`, so exactly `m - first` potions work. A potion at exactly `need` gives a product of
at least `success` (`need` is the rounded-up quotient), which is why the search uses
`bisect_left`, "first at least", and not `bisect_right`.

## Another way: sort both and sweep

Sort the spells too (remembering each one's original index) and walk them from weakest to
strongest. A stronger spell needs a weaker potion, so `need` only goes down, and the pointer to
the first working potion only moves left. One pass over each list after sorting:
O(n log n + m log m), with two pointers instead of binary searches. It's a good follow-up answer;
the binary search version is simpler because it leaves the spells alone.

## Complexity

- **Time: O((n + m) log m).** O(m log m) to sort the potions, then O(log m) per spell. For
  10^5 of each that's a few million steps, against 10^10 for the brute force.
- **Space: O(m)** for the sorted copy (O(1) extra if you may sort `potions` in place), plus the
  O(n) output.

## Pitfalls and variations

- **Overflow.** In Java and C++, `success` needs a `long` and so does `spell * potion`. With ints,
  10^5 × 10^5 wraps around to a negative number and the pair is lost.
- **`bisect_right` instead of `bisect_left`.** It skips every potion exactly at the threshold,
  and those always work: Example 2 gives `[1, 2]`.
- **Truncating instead of rounding up.** `success // s` is one too small whenever `s` doesn't
  divide `success`: for spell 4 and `success = 18` it gives 4, and the potion of strength 4 would
  count with a product of 16.
- **Sorting the spells and forgetting their order.** The output is per original spell. If you
  sort them for the two-pointer version, sort indices, not values.
- **Follow-up: many more spells than potions, or the reverse.** Sort whichever list you search;
  sorting the potions and searching per spell is O((n + m) log m). If `n` is small, sorting
  nothing and scanning (O(n · m)) can even be cheaper.
- **Follow-up: the total number of successful pairs.** Sum the counts; or sort both and use the
  two-pointer sweep.
- **Follow-up: potions arrive and leave over time.** Keep them in a sorted structure (a balanced
  tree, or a Fenwick tree over the strengths, which are at most 10^5) so each count stays
  O(log m).
- **The same "sort once, binary-search per query" move** answers any batch of "how many values
  are at least x?" questions, such as counting, for each element of one array, the elements of
  another array below it.
