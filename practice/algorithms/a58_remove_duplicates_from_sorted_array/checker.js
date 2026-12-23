// checker.py in JavaScript, for Java and C++ solutions (the app checks their answers in the
// browser, in static/judge.js). Keep the two in step.
function check(args, expect, actual) {
  const [nums] = args;
  const unique = [...new Set(nums)].sort((a, b) => a - b);
  const k = unique.length;
  if (!Array.isArray(actual)) return "nums should still be a list after the call.";
  if (actual.length < k) {
    return `nums has ${actual.length} elements after the call, but k = ${k} values must be kept.`;
  }
  const head = actual.slice(0, k);
  const i = unique.findIndex((x, j) => head[j] !== x);
  if (i === -1) return true;
  if (k <= 12) {
    return `The first k = ${k} elements of nums are ${JSON.stringify(head)}; they should be ${JSON.stringify(unique)}: each value once, in increasing order.`;
  }
  return `nums[${i}] is ${head[i]}, but the first k = ${k} elements should be each value once, in increasing order, which puts ${unique[i]} there.`;
}
