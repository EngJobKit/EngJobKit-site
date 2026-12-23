Write the string `s` in a zigzag over `numRows` rows: the first character goes in row 0, and the
following ones go down one row at a time to the bottom row (`numRows - 1`), then diagonally back up
one row at a time to the top, then down again, and so on until `s` runs out. Then read the
characters row by row, top to bottom, each row from left to right.

Return the string read that way.

**Example 1**

```
Input:  s = "ALGORITHMS", numRows = 3
Output: "ARMLOIHSGT"
```

```grid
rowlabels: 0 1 2
A _ R _ M
L O I H S
G _ T _ _
caption: down A L G, up O, down R I T, up H, down M S
```

Row 0 reads `"ARM"`, row 1 `"LOIHS"` and row 2 `"GT"`.

**Example 2**

```
Input:  s = "ZIGZAGGING", numRows = 4
Output: "ZGIGIGANZG"
```

```grid
rowlabels: 0 1 2 3
Z _ _ G
I _ G I
G A _ N
Z _ _ G
caption: down Z I G Z, up A G, down G I N G
```

The rows read `"ZG"`, `"IGI"`, `"GAN"` and `"ZG"`.

**Example 3**

```
Input:  s = "HELLO", numRows = 1
Output: "HELLO"
```

With one row there is no zigzag: every character is in row 0.

**Constraints**

- `1 <= len(s) <= 1000`
- `s` contains English letters (upper and lower case), `,` and `.`.
- `1 <= numRows <= 1000`
