// checker.py in JavaScript, for Java and C++ solutions (the app checks their answers in the
// browser, in static/judge.js). Keep the two in step.
function check(args, expect, actual) {
  const [nums1, nums2, k] = args;
  if (!Array.isArray(actual)) return `Return a list of pairs, not ${actual === null ? "null" : typeof actual}.`;
  if (actual.length !== expect.length) return `Return k = ${k} pairs; got ${actual.length}.`;
  for (const pair of actual) {
    if (!Array.isArray(pair) || pair.length !== 2 || !pair.every(Number.isInteger)) {
      return `Each pair must be a list of two integers [u, v]; got ${JSON.stringify(pair)}.`;
    }
  }

  // Each value pair [u, v] can be made (count of u in nums1) * (count of v in nums2) times.
  const tally = (values) => {
    const counts = new Map();
    for (const x of values) counts.set(x, (counts.get(x) || 0) + 1);
    return counts;
  };
  const count1 = tally(nums1);
  const count2 = tally(nums2);
  const used = new Map();
  for (const [u, v] of actual) {
    const key = `${u},${v}`;
    used.set(key, (used.get(key) || 0) + 1);
  }
  for (const [key, times] of used) {
    const [u, v] = key.split(",").map(Number);
    const available = (count1.get(u) || 0) * (count2.get(v) || 0);
    if (available === 0) return `[${u}, ${v}] is not a pair: ${u} must come from nums1 and ${v} from nums2.`;
    if (times > available) {
      return `[${u}, ${v}] appears ${times} times, but nums1 and nums2 can only make it ${available} time${available !== 1 ? "s" : ""}.`;
    }
  }

  const byValue = (a, b) => a - b;
  const mine = actual.map(([u, v]) => u + v).sort(byValue);
  const best = expect.map(([u, v]) => u + v).sort(byValue);
  for (let i = 0; i < mine.length; i++) {
    if (mine[i] !== best[i]) {
      return `Your pairs' sums, sorted, are not the ${k} smallest: sum number ${i + 1} is ${mine[i]}, but it should be ${best[i]}.`;
    }
  }
  return true;
}
