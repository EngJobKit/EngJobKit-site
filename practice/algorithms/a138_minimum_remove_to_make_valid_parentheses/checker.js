// checker.py in JavaScript, for Java and C++ solutions (the app checks their answers in the
// browser, in static/judge.js). Keep the two in step.
function check(args, expect, actual) {
  const [s] = args;
  const show = (text) => (text.length <= 60 ? JSON.stringify(text) : `${JSON.stringify(text.slice(0, 57))}...`);
  if (typeof actual !== "string") return `Return a string, not ${actual === null ? "null" : typeof actual}.`;
  let j = 0;
  for (let i = 0; i < s.length && j < actual.length; i++) {
    if (s[i] === actual[j]) j++;
  }
  if (j < actual.length) return `${show(actual)} can't be made from s by removing characters: keep the rest in order.`;
  let balance = 0;
  for (let i = 0; i < actual.length; i++) {
    if (actual[i] === "(") balance++;
    else if (actual[i] === ")") {
      balance--;
      if (balance < 0) return `${show(actual)} is not valid: the ')' at index ${i} closes nothing.`;
    }
  }
  if (balance) return `${show(actual)} is not valid: ${balance} '(' left open.`;
  if (actual.length < expect.length) {
    return `${show(actual)} removes ${s.length - actual.length} characters, but removing ${s.length - expect.length} is enough, as in ${show(expect)}.`;
  }
  return actual.length === expect.length;
}
