// checker.py in JavaScript, for Java and C++ solutions (the app checks their answers in the
// browser, in static/judge.js). Keep the two in step.
function check(args, expect, actual) {
  if (typeof actual !== "number") return `Return a number, not ${actual === null ? "null" : typeof actual}.`;
  // Written this way so that NaN fails too.
  if (!(Math.abs(actual - expect) <= 1e-5)) {
    return `${actual} is not the largest average of a window of length k: expected ${expect}.`;
  }
  return true;
}
