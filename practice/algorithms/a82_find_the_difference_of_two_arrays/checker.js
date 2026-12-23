// checker.py in JavaScript, for Java and C++ solutions (the app checks their answers in the
// browser, in static/judge.js). Keep the two in step.
function check(args, expect, actual) {
  if (!Array.isArray(actual) || actual.length !== 2 || !actual.every(Array.isArray)) {
    return "Return a list of two lists: [values only in nums1, values only in nums2].";
  }
  const names = ["answer[0] (in nums1, not in nums2)", "answer[1] (in nums2, not in nums1)"];
  for (let side = 0; side < 2; side++) {
    const got = actual[side];
    const name = names[side];
    if (!got.every(Number.isInteger)) return `${name} should hold only integers.`;
    const gotSet = new Set(got);
    const wantSet = new Set(expect[side]);
    if (gotSet.size !== got.length) return `${name} lists a value more than once: ${JSON.stringify(got)}.`;
    const missing = [...wantSet].filter((x) => !gotSet.has(x)).sort((a, b) => a - b);
    const extra = [...gotSet].filter((x) => !wantSet.has(x)).sort((a, b) => a - b);
    const problems = [];
    if (missing.length) problems.push(`is missing ${JSON.stringify(missing)}`);
    if (extra.length) problems.push(`should not contain ${JSON.stringify(extra)}`);
    if (problems.length) return `${name} ${problems.join(" and ")}.`;
  }
  return true;
}
