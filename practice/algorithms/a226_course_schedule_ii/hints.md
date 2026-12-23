**Hint 1.** Draw one node per course and an arrow `b → a` for each pair `[a, b]`. Which courses can
you take on the very first day? What changes once you have taken one of them?

**Hint 2.** A course can be taken once all of its prerequisites are taken. Keep a count per course
of the prerequisites it is still missing. The courses with a count of 0 are ready right now.

**Hint 3.** Taking a course only lowers the counts of the courses it unlocks, its outgoing arrows.
So there is no need to rescan every course after each step: keep the ready courses in a queue,
and when a count drops to 0, add that course to the queue.

**Hint 4.** Courses on a cycle never reach 0, so they never join the queue. When the queue runs
dry, the courses you took form an order if there are all `numCourses` of them. Otherwise some
courses wait on a cycle: return `[]`. This is
[Kahn's algorithm](#/algo/learn/patterns/topological-sort-and-cycles).
