// checker.py in JavaScript, for Java and C++ solutions (the app checks their answers in the
// browser, in static/judge.js). Keep the two in step.
function check(args, expect, actual) {
  const [nums, val] = args;
  const kept = nums.filter((x) => x !== val);
  const k = kept.length;
  if (!Array.isArray(actual)) return "nums should still be a list after the call.";
  if (actual.length < k) {
    return `nums has ${actual.length} elements after the call, but k = ${k} values must be kept.`;
  }
  const head = actual.slice(0, k);
  const count = (list) => {
    const m = new Map();
    for (const x of list) m.set(x, (m.get(x) || 0) + 1);
    return m;
  };
  const got = count(head);
  const want = count(kept);
  const values = [...new Set([...got.keys(), ...want.keys()])].sort((a, b) => a - b);
  const wrong = values.find((x) => (got.get(x) || 0) !== (want.get(x) || 0));
  if (wrong === undefined) return true;
  if (k <= 12) {
    return `The first k = ${k} elements of nums are ${JSON.stringify(head)}; they should be ${JSON.stringify(kept)}, in any order.`;
  }
  return `The first k = ${k} elements of nums should be the elements that aren't ${val}, in any order, but ${wrong} appears ${got.get(wrong) || 0} times there instead of ${want.get(wrong) || 0}.`;
}
