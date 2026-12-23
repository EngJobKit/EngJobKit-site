A degree has `numCourses` courses, labeled `0` to `numCourses - 1`. Each entry
`prerequisites[i] = [a, b]` says that course `b` must be finished before course `a` can start.

Return an order in which you can take **every** course, one at a time, so that each course comes
after all of its prerequisites. If several orders work, return any of them. If no order works,
return an empty list.

**Example 1**

```
Input:  numCourses = 3, prerequisites = [[0, 1], [2, 0]]
Output: [1, 0, 2]
```

Course 1 comes before 0, and 0 before 2. This is the only order that works.

**Example 2**

```
Input:  numCourses = 5, prerequisites = [[3, 0], [3, 1], [4, 3], [2, 1]]
Output: [0, 1, 3, 2, 4]
```

Course 3 needs 0 and 1, course 4 needs 3, and course 2 needs 1. An arrow below means "take this
course before that one". `[1, 2, 0, 3, 4]` and `[0, 1, 2, 3, 4]` are right too; any order that
respects every arrow is accepted.

```mermaid
flowchart LR
  c0((0)) --> c3((3))
  c1((1)) --> c3
  c3 --> c4((4))
  c1 --> c2((2))
```

**Example 3**

```
Input:  numCourses = 4, prerequisites = [[1, 0], [2, 1], [3, 2], [1, 3]]
Output: []
```

Course 0 can be taken, but 1 must come before 2, 2 before 3, and 3 before 1. Those three wait for
each other in a circle, so no order includes them all.

```mermaid
flowchart LR
  c0((0)) --> c1((1)):::bad
  c1 --> c2((2)):::bad
  c2 --> c3((3)):::bad
  c3 --> c1
```

**Constraints**

- `1 <= numCourses <= 10^4`
- `0 <= len(prerequisites) <= 10^4`
- `prerequisites[i] = [a, b]` with `0 <= a, b < numCourses`. No pair appears twice.
- A course may list itself (`[a, a]`); then it can never be taken.
