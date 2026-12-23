// checker.py in JavaScript, for Java and C++ solutions (the app checks their answers in the
// browser, in static/judge.js). Keep the two in step.
function check(args, expect, actual) {
  const [nums] = args;
  if (!Array.isArray(actual)) return `Return the root of a tree, not ${actual === null ? "null" : typeof actual}.`;

  // Rebuild the tree as arrays: vals[i], and left[i] and right[i] as indices (-1 for none).
  const vals = [];
  const left = [];
  const right = [];
  if (actual.length && actual[0] !== null) {
    vals.push(actual[0]);
    left.push(-1);
    right.push(-1);
    const queue = [0];
    let head = 0;
    let i = 1;
    while (head < queue.length && i < actual.length) {
      const node = queue[head++];
      for (const side of [left, right]) {
        if (i < actual.length && actual[i] !== null) {
          vals.push(actual[i]);
          left.push(-1);
          right.push(-1);
          side[node] = vals.length - 1;
          queue.push(vals.length - 1);
        }
        i++;
      }
    }
  }

  // In-order walk with an explicit stack (a wrong answer can be very deep).
  const order = [];
  const stack = [];
  let node = vals.length ? 0 : -1;
  while (stack.length || node !== -1) {
    while (node !== -1) {
      stack.push(node);
      node = left[node];
    }
    node = stack.pop();
    order.push(vals[node]);
    node = right[node];
  }
  if (order.length !== nums.length) return `The tree has ${order.length} nodes, but nums has ${nums.length} values.`;
  for (let k = 0; k < nums.length; k++) {
    if (order[k] !== nums[k]) {
      return `An in-order walk of a BST built from nums gives nums back, but this tree's value number ${k} in in-order is ${JSON.stringify(order[k])}, not ${nums[k]}.`;
    }
  }

  // Heights, children first: in level order a child always comes after its parent.
  const height = new Array(vals.length).fill(0);
  for (let v = vals.length - 1; v >= 0; v--) {
    const hl = left[v] !== -1 ? height[left[v]] : 0;
    const hr = right[v] !== -1 ? height[right[v]] : 0;
    if (Math.abs(hl - hr) > 1) {
      return `The tree is not height-balanced: below ${vals[v]}, the left subtree has height ${hl} and the right subtree has height ${hr}.`;
    }
    height[v] = 1 + Math.max(hl, hr);
  }
  return true;
}
