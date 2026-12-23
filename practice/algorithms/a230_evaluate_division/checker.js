// checker.py in JavaScript, for Java and C++ solutions (the app checks their answers in the
// browser, in static/judge.js). Keep the two in step.
function check(args, expect, actual) {
  const queries = args[2];
  if (!Array.isArray(actual) || actual.length !== queries.length) {
    return `Return a list with one answer per query (${queries.length} queries).`;
  }
  const show = (x) => String(Number(x.toPrecision(6)));
  for (let i = 0; i < queries.length; i++) {
    const [c, d] = queries[i];
    const want = expect[i];
    const got = actual[i];
    if (typeof got !== "number") return `Answer ${i} (${c} / ${d}) is not a number.`;
    // Written as "not <=" so that NaN, which compares false with everything, fails.
    if (!(Math.abs(got - want) <= 1e-5 * Math.max(1, Math.abs(want)))) {
      return `Query ${i}, ${c} / ${d}: expected ${show(want)}, got ${show(got)}.`;
    }
  }
  return true;
}
