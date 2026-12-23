// checker.py in JavaScript, for Java and C++ solutions (the app checks their answers in the
// browser, in static/judge.js). Keep the two in step.
function check(args, expect, actual) {
  const [numCourses, prerequisites] = args;
  if (!Array.isArray(actual)) return `Return a list of courses, not ${actual === null ? "null" : typeof actual}.`;
  if (expect.length === 0) {
    if (actual.length) {
      return "Some courses wait for each other in a cycle, so no order includes every course: return an empty list.";
    }
    return true;
  }
  if (actual.length === 0) {
    const shown = expect.slice(0, 8).join(", ") + (expect.length > 8 ? ", ..." : "");
    return `Every course can be taken, for example in the order [${shown}]: return an order.`;
  }
  if (!actual.every((c) => Number.isInteger(c))) return "Return a list of course numbers (integers).";
  const position = new Array(numCourses).fill(-1);
  if (actual.length !== numCourses) return `Return each of the ${numCourses} courses exactly once.`;
  for (let i = 0; i < actual.length; i++) {
    const c = actual[i];
    if (c < 0 || c >= numCourses || position[c] !== -1) {
      return `Return each of the ${numCourses} courses exactly once.`;
    }
    position[c] = i;
  }
  for (const [course, prereq] of prerequisites) {
    if (position[prereq] > position[course]) return `Course ${course} comes before its prerequisite ${prereq}.`;
  }
  return true;
}
