class Solution:
    def simplifyPath(self, path: str) -> str:
        # The directories from the root down to where we are. ".." leaves the directory entered
        # most recently, so they form a stack: last in, first out.
        dirs: list[str] = []
        # Splitting at every "/" turns "//" into an empty piece, and a trailing "/" into an empty
        # last piece. Neither means anything.
        for part in path.split("/"):
            if part == "..":
                if dirs:  # the root has no parent: ".." at the root stays there
                    dirs.pop()
            elif part and part != ".":
                # Skip "" and "." (they don't move us). Anything else is a name, even "...":
                # compare with "." and ".." exactly, never with startswith(".").
                dirs.append(part)
        # A "/" before every name. With no names left this is "/", the root.
        return "/" + "/".join(dirs)
