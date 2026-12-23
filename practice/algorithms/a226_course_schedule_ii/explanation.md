## Understand the problem

Turn the courses into a [directed graph](#/algo/learn/data-structures/graphs): one node per course
and an arrow `b → a` for each pair `[a, b]`, read "take `b` before `a`". We want a list of all the
nodes in which every arrow points forwards, a *topological order*.

Such an order exists exactly when the graph has no cycle. On a cycle every course waits for
another course on it, so none of them can go first. Without a cycle, some course has no
prerequisites at all; take it, remove it, and the rest still has no cycle, so repeat.

Usually many orders work. In Example 2, courses 0 and 1 need nothing, so either can go first,
and course 2 only needs 1, so it can go anywhere after 1. That is why the tests accept any valid
order. Things to settle before coding:

- **Courses that appear in no pair** still belong in the answer. With no prerequisites at all,
  the answer is every course, in any order.
- **A course that lists itself**, `[a, a]`, is a cycle of length one: return `[]`.
- **A cycle anywhere** means `[]`, even if most courses could be taken. In Example 3, course 0 is
  fine, but 1, 2 and 3 wait for each other. Return `[]`, not `[0]`.

## Brute force

Do what you would do by hand: scan the courses for one that is not taken and has all its
prerequisites taken, take it, and scan again from the start. Stop when every course is taken, or
when a scan finds nothing (a cycle).

Keeping a count of missing prerequisites per course makes each check O(1), but each scan still
walks the courses from 0, so V courses cost **O(V²)** in all. It hurts when many low-numbered
courses are waiting: here courses 0 to 3 need course 7, and 4 to 7 need nothing (a dash marks a
course already taken).

```array
label: missing
values: 1 1 1 1 0 0 0 0
pointers: scan=4
dim: 0..3
caption: scan 1 walks past the four waiting courses to find course 4
---
label: missing
values: 1 1 1 1 - 0 0 0
pointers: scan=5
dim: 0..3
caption: scan 2 walks past all four again to reach course 5
```

With 5,000 courses waiting and 5,000 to take before them, that is 25 million checks, for work
that should take about 15,000 steps.

## The key insight: only the courses you just unlocked can become ready

When you take a course, the only counts that change are those of the courses it unlocks, along its
outgoing arrows. A course that wasn't ready before can only become ready at the moment its count
drops to 0. So there is no need to scan: keep the ready courses in a
[queue](#/algo/learn/data-structures/stacks-and-queues), and whenever a count reaches 0, add that
course to it. This is [Kahn's algorithm](#/algo/learn/patterns/topological-sort-and-cycles).

```mermaid
flowchart TD
  A["count each course's missing prerequisites"] --> B["queue every course with 0 missing"]
  B --> C{"queue empty?"}
  C -- no --> D["take the next course, append it to order"]
  D --> E["lower the count of each course it unlocks,<br/>queue any that reach 0"]
  E --> C
  C -- yes --> F{"len(order) == numCourses?"}
  F -- yes --> G["return order"]:::good
  F -- no --> H["return [] (a cycle)"]:::bad
```

On Example 2, the arrows are `0 → 3`, `1 → 3`, `3 → 4` and `1 → 2`. The counts start at
`[0, 0, 1, 2, 1]` (a dash marks a course already taken):

```array
label: missing
values: 0 0 1 2 1
highlight: 0 1
caption: courses 0 and 1 need nothing. queue = [0, 1]
---
label: missing
values: - 0 1 1 1
caption: take 0: course 3 drops to 1. queue = [1], order = [0]
---
label: missing
values: - - 0 0 1
highlight: 2 3
caption: take 1: courses 3 and 2 drop to 0. queue = [3, 2], order = [0, 1]
---
label: missing
values: - - 0 - 0
highlight: 4
caption: take 3: course 4 drops to 0. queue = [2, 4], order = [0, 1, 3]
---
label: missing
values: - - - - -
caption: take 2, then 4. order = [0, 1, 3, 2, 4], all five courses
```

On Example 3 the counts start at `[0, 2, 1, 1]`. Course 0 is taken and lowers course 1 to 1, and
then the queue is empty. Courses 1, 2 and 3 each still wait for another course of the cycle, so
`order` holds 1 course out of 4 and the answer is `[]`.

## The solution

```solution
```

**Why it is correct.** A course joins the queue only when its count is 0, that is, after all of
its prerequisites have been appended to `order`. So every course in `order` comes after its
prerequisites. If there is no cycle, every course is eventually taken: if some were left over,
each of them would be waiting for another left-over course, and following those waits backwards
from any of them would have to loop, which is a cycle. If there is a cycle, its courses can never
reach 0, so `order` comes up short and we return `[]`.

What to watch for:

- **Check the length at the end.** Returning `order` as it stands hands back a partial order when
  there is a cycle.
- **The direction of the pairs.** `[a, b]` means `b` first. Mixing that up builds the reversed
  graph, whose orders are exactly backwards, and every test fails.
- **A stack works as well as a queue.** Any ready course can go next, so popping from either end
  gives a valid (different) order. The queue just takes courses roughly term by term.

## Another way: DFS, appending each course when it is done

A [depth-first search with three states](#/algo/learn/patterns/topological-sort-and-cycles)
(unvisited, visiting, done) finds cycles, and it also produces an order. Point the arrows from each
course to its prerequisites. A course becomes *done* only after all of its prerequisites are done,
so appending each course at that moment lists prerequisites first:

```python
class Solution:
    def findOrder(self, numCourses: int, prerequisites: list[list[int]]) -> list[int]:
        needs = [[] for _ in range(numCourses)]
        for course, prereq in prerequisites:
            needs[course].append(prereq)
        UNVISITED, VISITING, DONE = 0, 1, 2
        state = [UNVISITED] * numCourses
        order = []

        def visit(course: int) -> bool:
            """Place course and everything it needs. True if that runs into a cycle."""
            state[course] = VISITING
            for prereq in needs[course]:
                if state[prereq] == VISITING:  # back onto the current path: a cycle
                    return True
                if state[prereq] == UNVISITED and visit(prereq):
                    return True
            state[course] = DONE
            order.append(course)  # all of its prerequisites are already in order
            return False

        for course in range(numCourses):
            if state[course] == UNVISITED and visit(course):
                return []
        return order
```

With the arrows the other way (`unlocks[prereq].append(course)`), the done order lists every
course *after* the courses that depend on it, so reverse it at the end. The recursion can go as
deep as the longest chain of prerequisites. That is fine in Python with a raised limit, but in a
language with a small stack, or for very long chains, Kahn's algorithm (no recursion) is the safer
choice.

## Complexity

With V courses and E pairs:

- **Time: O(V + E).** Building the lists reads each pair once. Each course enters and leaves the
  queue at most once, and when it leaves, each of its outgoing arrows lowers one count once.
- **Space: O(V + E)** for the adjacency lists, plus O(V) for the counts, the queue and the order.

## Pitfalls and variations

- **Returning the partial order on a cycle.** The answer is `[]`, not the courses that could be
  taken.
- **Building the graph only from courses that appear in pairs** (a dict) forgets the courses with
  no pairs, which must still be in the order. A list with one entry per course covers them.
- **Duplicate pairs.** If the same pair could appear twice, Kahn's algorithm still works as long
  as the count and the arrow are both added twice. Deduplicating only one of them breaks it.
- **Just "is it possible?"** That is [Course Schedule](#/algo/problem/a12_course_schedule): the
  same algorithm, returning `len(order) == numCourses`.
- **The smallest order, or a specific tie-break.** Replace the queue with a min-heap: the smallest
  ready course always goes next, giving the lexicographically smallest valid order in
  O((V + E) log V).
- **The fewest terms** when any number of courses can be taken per term. Process the queue
  level by level, as in [BFS by levels](#/algo/learn/patterns/bfs-by-levels-and-shortest-paths):
  each level is one term, and the number of levels is the length of the longest prerequisite
  chain.
- **Is the order unique?** It is exactly when the queue never holds more than one course. Two
  ready courses at once could go in either order.
- **Courses with durations and deadlines** are a different problem, solved greedily with a heap:
  [Course Schedule III](#/algo/problem/a13_course_schedule_iii).
