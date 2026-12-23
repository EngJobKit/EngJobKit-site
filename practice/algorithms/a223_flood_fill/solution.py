class Solution:
    def floodFill(self, image: list[list[int]], sr: int, sc: int, color: int) -> list[list[int]]:
        start = image[sr][sc]
        if start == color:
            # Nothing would change. Without this check the fill below never ends: a recoloured
            # pixel would still match `start`, so it would be pushed again and again.
            return image

        rows, cols = len(image), len(image[0])
        # Depth-first search with an explicit stack. Recolouring a pixel is also what marks it
        # as visited: once it holds `color`, it no longer matches `start`. An explicit stack
        # rather than recursion, because the region can be the whole image, and recursion
        # that deep can run out of call stack.
        image[sr][sc] = color
        stack = [(sr, sc)]
        while stack:
            r, c = stack.pop()
            for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
                if 0 <= nr < rows and 0 <= nc < cols and image[nr][nc] == start:
                    image[nr][nc] = color  # recolour when pushed, so nothing is pushed twice
                    stack.append((nr, nc))
        # The image was changed in place; returning it too is what the signature asks for.
        return image
