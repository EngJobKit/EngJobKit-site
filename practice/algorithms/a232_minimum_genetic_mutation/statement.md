A gene is a string of 8 characters, each one of `A`, `C`, `G` and `T`. A **mutation** changes
exactly one character of a gene, for example `AACCGGTT` → `AACCGGTA`.

You want to turn `startGene` into `endGene` by a sequence of mutations. Every gene produced along
the way, `endGene` included, must appear in `bank`, the list of valid genes. `startGene` itself is
valid even when it isn't in `bank`.

Return the fewest mutations needed, or `-1` if it can't be done. If `startGene` and `endGene` are
the same, the answer is `0`.

**Example 1**

```
Input:  startGene = "AAAACCCC", endGene = "AAAACCGG",
        bank = ["AAAACCCG", "AAAACCGG", "AAAACCCT"]
Output: 2
```

`AAAACCCC → AAAACCCG → AAAACCGG`. The two genes differ in two places, so one mutation can't do it.

**Example 2**

```
Input:  startGene = "GATTACAA", endGene = "GCTTACAT",
        bank = ["GATTACAT", "GCTTACAA", "GCTTACAT", "TATTACAA"]
Output: 2
```

Two routes work: through `GCTTACAA` or through `GATTACAT`.

**Example 3**

```
Input:  startGene = "CCCCCCCC", endGene = "CCCCGGGG",
        bank = ["CCCCGCCC", "CCCCGGCC", "CCCCGGGG"]
Output: -1
```

`CCCCCCCC → CCCCGCCC → CCCCGGCC` works, but the next step would need `CCCCGGGC` or `CCCCGGCG`,
and neither is in the bank.

**Example 4**

```
Input:  startGene = "AAAAAAAA", endGene = "AAAAAAAT", bank = ["AAAAAAAC"]
Output: -1
```

`endGene` is one mutation away, but it isn't in the bank, so it isn't a valid gene to end on.

**Constraints**

- `len(startGene) == len(endGene) == len(bank[i]) == 8`
- `0 <= len(bank) <= 5000`
- Every gene uses only `A`, `C`, `G` and `T`, and the genes in `bank` are distinct.
