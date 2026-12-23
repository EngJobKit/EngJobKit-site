// checker.py in JavaScript, for Java and C++ solutions (the app checks their answers in the
// browser, in static/judge.js). Keep the two in step.
function check(args, expect, actual) {
  if (typeof actual !== "number") return `Return a number, not ${actual === null ? "null" : typeof actual}.`;
  // Written as !(a <= b) so that NaN fails too.
  if (!(Math.abs(actual - expect) <= 1e-5 * Math.max(Math.abs(expect), 1e-300))) {
    return `Expected ${expect} (within a relative 1e-5), got ${actual}.`;
  }
  return true;
}
