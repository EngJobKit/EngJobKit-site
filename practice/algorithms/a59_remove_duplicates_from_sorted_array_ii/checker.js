// checker.py in JavaScript, for Java and C++ solutions (the app checks their answers in the
// browser, in static/judge.js). Keep the two in step.
function check(args, expect, actual) {
  const [nums] = args;
  const counts = new Map();
  for (const x of nums) counts.set(x, (counts.get(x) || 0) + 1);
  const want = [];
  for (const x of [...counts.keys()].sort((a, b) => a - b)) {
    for (let c = 0; c < Math.min(counts.get(x), 2); c++) want.push(x);
  }
  const k = want.length;
  if (!Array.isArray(actual)) return "nums should still be a list after the call.";
  if (actual.length < k) {
    return `nums has ${actual.length} elements after the call, but k = ${k} values must be kept.`;
  }
  const head = actual.slice(0, k);
  const i = want.findIndex((x, j) => head[j] !== x);
  if (i === -1) return true;
  if (k <= 12) {
    return `The first k = ${k} elements of nums are ${JSON.stringify(head)}; they should be ${JSON.stringify(want)}: each value at most twice, in increasing order.`;
  }
  return `nums[${i}] is ${head[i]}, but the first k = ${k} elements should be each value at most twice, in increasing order, which puts ${want[i]} there.`;
}
