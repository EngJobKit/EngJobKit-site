You are given `path`, an absolute path in a Unix-style file system: it starts at the root
directory, written `/`. Return its **canonical** form, the simplest path to the same place.

A path is read like this:

- `/` separates the names of directories. Several slashes in a row, such as `//`, count as one.
- `.` means the current directory, so it changes nothing.
- `..` means the parent directory. The root has no parent, so `..` at the root stays there.
- Any other name is an ordinary directory name, even one made only of dots, such as `...`.

The canonical path starts with a single `/`, separates names with exactly one `/`, contains no
`.` or `..`, and doesn't end with `/`, unless it is the root itself, `/`.

**Example 1**

```
Input:  path = "/usr//local/./bin/"
Output: "/usr/local/bin"
```

The double slash counts as one, the `.` changes nothing, and the trailing slash goes.

**Example 2**

```
Input:  path = "/home/ada/docs/../../bob/./notes"
Output: "/home/bob/notes"
```

The two `..` leave `docs` and then `ada`, so `bob` is entered from `home`.

```array
label: parts
values: home ada docs .. .. bob . notes
highlight: 3 4
dim: 1 2 6
caption: each ".." cancels the directory entered most recently
```

**Example 3**

```
Input:  path = "/../tmp/.../x/.."
Output: "/tmp/..."
```

The first `..` is at the root and stays there. `...` is an ordinary name, and the last `..` leaves
`x`.

**Constraints**

- `1 <= len(path) <= 5 * 10^4`
- `path` contains only English letters, digits, `.`, `/` and `_`.
- `path` starts with `/`.
