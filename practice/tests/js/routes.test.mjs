// The app's addresses: routes.js against the pages the build wrote (engjobkit/sitepages.py, which
// uses urls.py), and every link on those pages.
import assert from "node:assert/strict";
import { existsSync, readFileSync, readdirSync } from "node:fs";
import { dirname, join, relative } from "node:path";
import test from "node:test";
import { SITE, data, importSite } from "./harness.mjs";

const { publicPath, routeAt, slugOf } = await importSite("routes.js");

const PAGES = readdirSync(SITE, { recursive: true, withFileTypes: true })
  .filter((f) => f.name === "index.html" && !f.parentPath.includes("vendor"))
  .map((f) => relative(SITE, join(f.parentPath, f.name)).replaceAll("\\", "/"));
const addressOf = (file) => file.replace(/index\.html$/, "");

test("every page's address has a route, and that route has that address", () => {
  assert.ok(PAGES.length > 200, `only ${PAGES.length} pages`);
  for (const file of PAGES) {
    const address = addressOf(file);
    assert.equal(publicPath(routeAt(address)), address, address);
  }
});

test("a route's address leads back to the same page", () => {
  for (const route of [
    "#/", "#/coding", "#/algo", "#/design", "#/behavioral", "#/tech", "#/history", "#/plan",
    "#/problem/file-store", "#/problem/file-store/question", "#/problem/file-store/reference",
    "#/algo/problem/coin-change", "#/algo/problem/coin-change/hints", "#/algo/problem/coin-change/question",
    "#/algo/learn", "#/algo/learn/data-structures/hash-maps", "#/design/framework",
    "#/design/question/pastebin/reference", "#/design/learn/caching/eviction",
    "#/behavioral/guide", "#/behavioral/guide/themes", "#/behavioral/question/tight-deadline",
    "#/tech/react-swapi/state", "#/tech/react-swapi/files", "#/tech/react-swapi/files/src/App.tsx",
  ]) {
    const address = publicPath(route);
    assert.notEqual(address, null, route);
    const [path, hash] = address.split("#");
    assert.equal(routeAt(path, hash === undefined ? "" : `#${hash}`), route);
  }
});

test("your own pages have no address: they stay behind # on the front page", () => {
  for (const route of ["#/session/3", "#/algo/review/12", "#/design/session/1", "#/behavioral/review/2", "#/plan?app=x"]) {
    assert.equal(publicPath(route), null, route);
    assert.equal(routeAt("", route), route);
  }
});

test("an old #/ link wins over the address it's on", () => {
  assert.equal(routeAt("algorithms/coin-change/", "#/algo/problem/a01_two_sum"), "#/algo/problem/a01_two_sum");
});

test("no two items of a track share a slug, and no slug is taken by another page", () => {
  const taken = { algo: ["learn"], design: ["learn", "framework"], behavioral: ["guide"], coding: [] };
  const ids = {
    coding: data.problems.map((p) => p.problem.id),
    algo: data.algo.problems.map((p) => p.problem.id),
    design: data.design.questions.map((q) => q.question.id),
    behavioral: data.behavioral.questions.map((q) => q.id),
  };
  for (const [track, list] of Object.entries(ids)) {
    const slugs = [...list.map(slugOf), ...taken[track]];
    assert.equal(new Set(slugs).size, slugs.length, track);
  }
});

test("every link on every page leads somewhere", () => {
  const ids = new Map(); // file -> the ids on it
  const idsOf = (file) => {
    if (!ids.has(file)) ids.set(file, new Set([...readFileSync(file, "utf8").matchAll(/\bid="([^"]+)"/g)].map((m) => m[1])));
    return ids.get(file);
  };
  const broken = [];
  for (const file of PAGES) {
    const html = readFileSync(join(SITE, file), "utf8").replace(/<pre\b[\s\S]*?<\/pre>/g, "");
    for (const [, href] of html.matchAll(/<a\b[^>]*\bhref="([^"]*)"/g)) {
      if (/^(https?:|mailto:|\/$|\/jobs\/)/.test(href)) continue; // / and /jobs/ are the root build's
      const [path, hash] = href.split("#");
      if (path.endsWith("../privacy.html")) continue; // so is this
      const target = path ? join(SITE, dirname(file), path, path.endsWith("/") ? "index.html" : "") : join(SITE, file);
      if (href.startsWith("#/") || !existsSync(target)) { broken.push(`${file}: ${href}`); continue; }
      if (hash && hash !== "question" && !target.includes("files") && !idsOf(target).has(hash)) broken.push(`${file}: ${href} (no such section)`);
    }
  }
  assert.deepEqual(broken, []);
});

test("no two pages share a title or a description, and none is cut short or empty", () => {
  const seen = new Map();
  const problems = [];
  for (const file of PAGES) {
    const html = readFileSync(join(SITE, file), "utf8");
    const title = html.match(/<title>(.*?)<\/title>/)[1];
    const description = html.match(/<meta name="description" content="([^"]*)">/)?.[1] ?? "";
    if (description.length < 40 || description.length > 220) problems.push(`${file}: a description of ${description.length} characters`);
    for (const text of [title, description]) {
      if (seen.has(text)) problems.push(`${file} and ${seen.get(text)}: ${text}`);
      seen.set(text, file);
    }
  }
  assert.deepEqual(problems, []);
});
