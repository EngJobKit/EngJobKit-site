// Runs the Java and C++ reference solutions against every test of their problems, hidden ones
// included, at the page's time limits, on the built site's compilers (what the browser runs).
//
//   node tools/check_solutions.mjs java a01_two_sum p4_database   # some problems
//   node tools/check_solutions.mjs cpp                            # all of them
//
// The solutions sit beside the Python ones: algorithms/<id>/solution.java and .cpp, and
// reference/<id>/solution.java and .cpp. $ENGJOBKIT_CONTENT points at another practice/ folder.
import { pool, problems } from "../tests/js/sweep.mjs";

const [language, ...wanted] = process.argv.slice(2);
if (!["java", "cpp"].includes(language)) {
  console.error("usage: node tools/check_solutions.mjs java|cpp [problem ids]");
  process.exit(2);
}

const all = problems(language, process.env.ENGJOBKIT_CONTENT);
const found = wanted.length ? all.filter((x) => wanted.includes(x.id)) : all;
const missing = wanted.filter((id) => !found.some((x) => x.id === id));
for (const id of missing) console.log(`FAIL ${id}: no such problem`);

const workers = pool(language, Math.min(found.length || 1, 8));
let failed = missing.length;
await Promise.all(found.map(async (item) => {
  const wrong = await workers.run("solution", item);
  if (wrong.length) failed += 1;
  console.log(`${wrong.length ? "FAIL" : "ok"}   ${item.id}`);
  for (const text of wrong.slice(0, 6)) console.log(`     ${text.slice(0, 400)}`);
}));
console.log(failed ? `${failed} failed` : `OK: ${found.length} checked`);
process.exit(failed ? 1 : 0);
