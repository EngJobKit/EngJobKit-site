// checker.py in JavaScript, for Java and C++ solutions (the app checks their answers in the
// browser, in static/judge.js). Keep the two in step.
function check(args, expect, actual) {
  const [nums] = args;
  if (!Number.isInteger(actual)) return `Return an index (an int), not ${JSON.stringify(actual)}.`;
  if (actual < 0 || actual >= nums.length) return `${actual} is not an index of nums (0 to ${nums.length - 1}).`;
  const value = nums[actual];
  if (actual > 0 && nums[actual - 1] > value) {
    return `Index ${actual} (${value}) isn't a peak: its left neighbor is ${nums[actual - 1]}.`;
  }
  if (actual < nums.length - 1 && nums[actual + 1] > value) {
    return `Index ${actual} (${value}) isn't a peak: its right neighbor is ${nums[actual + 1]}.`;
  }
  return true;
}
