// checker.py in JavaScript, for Java and C++ solutions (the app checks their answers in the
// browser, in static/judge.js). Keep the two in step.
function check(args, expect, actual) {
  if (typeof actual !== "number") return `Return a number, not ${actual === null ? "null" : typeof actual}.`;
  if (Math.abs(actual - expect) > 1e-5 * Math.max(1, Math.abs(expect))) return `Expected ${expect}, got ${actual}.`;
  return true;
}
