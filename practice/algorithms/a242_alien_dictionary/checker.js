// checker.py in JavaScript, for Java and C++ solutions (the app checks their answers in the
// browser, in static/judge.js). Keep the two in step.
function check(args, expect, actual) {
  const [words] = args;
  const q = JSON.stringify;
  if (typeof actual !== "string") return `Return a string, not ${actual === null ? "null" : typeof actual}.`;
  if (actual === "") {
    if (expect === "") return true;
    return `An alphabet exists, for example ${q(expect)}: return one instead of "".`;
  }
  const none = expect === "" ? ' No alphabet sorts these words, so the answer is "".' : "";

  const letters = new Set();
  for (const word of words) for (const ch of word) letters.add(ch);
  const pos = new Map();
  for (const ch of actual) {
    if (!letters.has(ch)) return `${q(ch)} isn't in any word.` + none;
    if (pos.has(ch)) return `${q(ch)} appears twice in ${q(actual)}.` + none;
    pos.set(ch, pos.size);
  }
  const left = [...letters].filter((ch) => !pos.has(ch)).sort().join("");
  if (left) return `${q(actual)} leaves out ${q(left)}: every letter of words belongs in the answer.` + none;

  for (let i = 0; i + 1 < words.length; i++) {
    const first = words[i], second = words[i + 1];
    const len = Math.min(first.length, second.length);
    let j = 0;
    while (j < len && first[j] === second[j]) j++;
    if (j < len) {
      const a = first[j], b = second[j];
      if (pos.get(a) > pos.get(b)) {
        return `words[${i}] = ${q(first)} comes before words[${i + 1}] = ${q(second)}, so ${q(a)} must come before ${q(b)}, but ${q(actual)} puts it after.` + none;
      }
    } else if (first.length > second.length) {
      return `words[${i}] = ${q(first)} is followed by its own prefix ${q(second)}, which no alphabet allows: return "".`;
    }
  }
  if (expect === "") return 'No alphabet sorts these words: return "".';
  return true;
}
