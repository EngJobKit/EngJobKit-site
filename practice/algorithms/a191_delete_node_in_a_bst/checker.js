// checker.py in JavaScript, for Java and C++ solutions (the app checks their answers in the
// browser, in static/judge.js). Keep the two in step.
function check(args, expect, actual) {
  const [values, key] = args;
  if (!Array.isArray(actual)) return "Return the root of the tree (or null if it is now empty).";
  // Rebuild the returned tree from its level order: nodes are [value, left, right].
  let root = null;
  if (actual.length && actual[0] !== null) {
    root = [actual[0], null, null];
    const queue = [root];
    let head = 0, i = 1;
    while (head < queue.length && i < actual.length) {
      const node = queue[head++];
      for (const side of [1, 2]) {
        if (i < actual.length && actual[i] !== null) {
          node[side] = [actual[i], null, null];
          queue.push(node[side]);
        }
        i++;
      }
    }
  }
  // In-order walk with an explicit stack (the tree can be 1,000 levels deep).
  const order = [], stack = [];
  let node = root;
  while (stack.length || node) {
    while (node) {
      stack.push(node);
      node = node[1];
    }
    node = stack.pop();
    order.push(node[0]);
    node = node[2];
  }

  const want = new Map(), got = new Map();
  for (const v of values) if (v !== null && v !== key) want.set(v, (want.get(v) ?? 0) + 1);
  for (const v of order) got.set(v, (got.get(v) ?? 0) + 1);
  if (got.has(key) && !want.has(key)) return `${key} is still in the tree.`;
  for (const [v, n] of got) if (n > 1) return `The value ${v} appears ${n} times in the tree.`;
  for (const v of want.keys()) if (!got.has(v)) return `The tree lost ${v}, which isn't the key.`;
  for (const v of got.keys()) if (!want.has(v)) return `The tree has ${v}, which wasn't in the input.`;
  for (let i = 1; i < order.length; i++) {
    if (order[i - 1] >= order[i]) {
      return `Not a binary search tree: an in-order walk must read increasing values, but ${order[i]} comes after ${order[i - 1]}.`;
    }
  }
  return true;
}
