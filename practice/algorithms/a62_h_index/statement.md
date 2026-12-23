A researcher has published `n` papers, and `citations[i]` is the number of times paper `i` has
been cited. Return the researcher's h-index: the largest number `h` such that at least `h` of the
papers have each been cited at least `h` times.

**Example 1**

```
Input:  citations = [4, 0, 6, 1, 5]
Output: 3
```

Three papers (cited 4, 6 and 5 times) have at least 3 citations each. There aren't four papers
with at least 4 citations: only three have that many.

```array
label: sorted
values: 6 5 4 1 0
highlight: 0..2
caption: in decreasing order: the top 3 papers each have at least 3 citations
```

**Example 2**

```
Input:  citations = [25, 8]
Output: 2
```

Both papers are cited at least twice. The h-index can't be more than the number of papers, however
often they're cited.

**Example 3**

```
Input:  citations = [0, 0]
Output: 0
```

No paper has a citation, so not even `h = 1` works.

**Constraints**

- `1 <= n <= 10^5`
- `0 <= citations[i] <= 10^9`

**Follow-up:** sorting gives an O(n log n) solution. Can you find the h-index in O(n) time?
