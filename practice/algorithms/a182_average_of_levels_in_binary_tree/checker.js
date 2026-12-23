// checker.py in JavaScript, for Java and C++ solutions (the app checks their answers in the
// browser, in static/judge.js). Keep the two in step.
function check(args, expect, actual) {
  if (!Array.isArray(actual)) return `Return a list of numbers, not ${actual === null ? "null" : typeof actual}.`;
  if (actual.length !== expect.length) {
    return `The tree has ${expect.length} levels, but the answer has ${actual.length} averages.`;
  }
  for (let i = 0; i < expect.length; i++) {
    const want = expect[i];
    const got = actual[i];
    if (typeof got !== "number" || Number.isNaN(got)) return `Level ${i}: ${JSON.stringify(got)} is not a number.`;
    if (Math.abs(got - want) > 1e-5 * Math.max(1, Math.abs(want))) {
      return `Level ${i}: the average is ${want}, but the answer has ${got}.`;
    }
  }
  return true;
}
