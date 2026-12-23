def check(args, expect, actual):
    """Many orders can be right, so check the answer itself: a list holding every course once in
    which each course comes after its prerequisites, or [] exactly when the reference found a
    cycle (an empty expect)."""
    num_courses, prerequisites = args
    if not isinstance(actual, list):
        return f"Return a list of courses, not {type(actual).__name__}."
    if not expect:
        if actual:
            return (
                "Some courses wait for each other in a cycle, so no order includes every "
                "course: return an empty list."
            )
        return True
    if not actual:
        shown = ", ".join(map(str, expect[:8])) + (", ..." if len(expect) > 8 else "")
        return f"Every course can be taken, for example in the order [{shown}]: return an order."
    if not all(isinstance(c, int) and not isinstance(c, bool) for c in actual):
        return "Return a list of course numbers (integers)."
    if len(actual) != num_courses or sorted(actual) != list(range(num_courses)):
        return f"Return each of the {num_courses} courses exactly once."
    position = {course: i for i, course in enumerate(actual)}
    for course, prereq in prerequisites:
        if position[prereq] > position[course]:
            return f"Course {course} comes before its prerequisite {prereq}."
    return True
