// checker.py in JavaScript, for Java and C++ solutions (the app checks their answers in the
// browser, in static/judge.js). Keep the two in step.
function check(args, expect, actual) {
  const [chars] = args;
  const want = [];
  let i = 0;
  while (i < chars.length) {
    let j = i;
    while (j < chars.length && chars[j] === chars[i]) j++;
    want.push(chars[i]);
    if (j - i > 1) want.push(...String(j - i)); // one entry per digit
    i = j;
  }
  if (!Array.isArray(actual)) return `chars should still be a list after the call, not ${actual === null ? "null" : typeof actual}.`;
  const got = actual.slice(0, want.length);
  if (got.length !== want.length || got.some((c, idx) => c !== want[idx])) {
    return `The first ${want.length} entries of chars should be ${JSON.stringify(want)}, but they are ${JSON.stringify(got)}.`;
  }
  return true;
}
