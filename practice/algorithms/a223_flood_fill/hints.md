**Hint 1.** Remember the starting pixel's colour first. The fill spreads to a neighbour only if
the neighbour has that original colour, and it must keep comparing against the original even
after pixels have been repainted.

**Hint 2.** This is a search over a grid: from each pixel you reach, try its four neighbours and
continue into those of the original colour. A depth-first search with a stack, or a breadth-first
search with a queue, both work.

**Hint 3.** Repainting a pixel can double as marking it visited, since a repainted pixel no longer
has the original colour. But what happens if the new colour *equals* the original one?

**Hint 4.** If `image[sr][sc] == color`, return the image at once: otherwise every repainted pixel
still matches and the search never ends. Each pixel is repainted at most once, so the fill is
O(m · n).
