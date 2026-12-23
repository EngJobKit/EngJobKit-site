You have `n` spells and `m` potions. `spells[i]` is the strength of spell `i` and `potions[j]` the
strength of potion `j`. A spell and a potion make a **successful pair** when the product of their
strengths is at least `success`.

Return a list of `n` integers whose `i`-th entry is the number of potions that make a successful
pair with spell `i`.

**Example 1**

```
Input:  spells = [2, 5, 1], potions = [3, 1, 4, 2, 6], success = 10
Output: [1, 4, 0]
```

Spell 2 reaches 10 only with the potion of strength 6 (2 × 6 = 12). Spell 5 reaches it with 3, 4,
2 and 6 (2 × 5 = 10 is exactly enough). Spell 1 never gets past 6.

```grid
collabels: 3 1 4 2 6
rowlabels: 2 5 1
6 2 8 4 12
15 5 20 10 30
3 1 4 2 6
highlight: 0,4 1,0 1,2 1,3 1,4
caption: spell (row) times potion (column); highlighted products reach 10
```

**Example 2**

```
Input:  spells = [4, 9], potions = [7, 2, 5], success = 18
Output: [2, 3]
```

4 × 7 = 28 and 4 × 5 = 20 succeed but 4 × 2 = 8 doesn't. For spell 9 every potion works, including
9 × 2 = 18, which equals `success`.

**Example 3**

```
Input:  spells = [100000, 7], potions = [99999, 100000], success = 10000000000
Output: [1, 0]
```

100000 × 100000 is exactly 10^10, but 100000 × 99999 falls just short. Products this large don't
fit in a 32-bit integer.

**Constraints**

- `n == len(spells)`, `m == len(potions)`
- `1 <= n, m <= 10^5`
- `1 <= spells[i], potions[j] <= 10^5`
- `1 <= success <= 10^10`
