from collections import deque


class Solution:
    def findOrder(self, numCourses: int, prerequisites: list[list[int]]) -> list[int]:
        # Kahn's algorithm: keep taking a course whose prerequisites have all been taken.
        # unlocks[b] lists the courses that need b (the arrows b -> a), and missing[a] counts the
        # prerequisites of a not taken yet. One entry per course, so courses that appear in no
        # pair are covered too.
        unlocks: list[list[int]] = [[] for _ in range(numCourses)]
        missing = [0] * numCourses
        for course, prereq in prerequisites:
            unlocks[prereq].append(course)
            missing[course] += 1

        # The courses with nothing missing can be taken right away.
        ready = deque(c for c in range(numCourses) if missing[c] == 0)
        order = []
        while ready:
            course = ready.popleft()
            order.append(course)  # every prerequisite of course is already in order
            # Taking course can only make the courses it unlocks ready, so only check those.
            for nxt in unlocks[course]:
                missing[nxt] -= 1
                if missing[nxt] == 0:  # that was the last prerequisite nxt was waiting for
                    ready.append(nxt)

        # A course on a cycle, or after one, never reaches 0 missing, so it never joins order.
        # Then no complete order exists: return [] rather than the partial one.
        return order if len(order) == numCourses else []
