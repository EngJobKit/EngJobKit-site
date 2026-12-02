// Cloudflare Web Analytics (analytics.js): its script loads on the live site only, unless this
// browser opted out on the privacy page.
import assert from "node:assert/strict";
import { describe, test } from "node:test";

import { importSite } from "./harness.mjs";

const { initAnalytics } = await importSite("analytics.js");

// The parts of `window` analytics.js uses. `saved` is what localStorage holds.
function page(url, saved = {}) {
  const added = [];
  const listeners = {};
  const status = { textContent: "" };
  const win = {
    location: new URL(url),
    localStorage: {
      getItem: (k) => saved[k] ?? null,
      setItem: (k, v) => { saved[k] = v; },
      removeItem: (k) => { delete saved[k]; },
    },
    addEventListener: (type, fn) => { listeners[type] = fn; },
    document: {
      createElement: (tag) => ({ tag, attrs: {}, setAttribute(k, v) { this.attrs[k] = v; } }),
      body: { append: (el) => added.push(el) },
      querySelectorAll: () => [status],
      addEventListener: (type, fn) => { listeners[type] = fn; },
    },
  };
  const press = (answer) => listeners.click({ target: { closest: () => ({ dataset: { analytics: answer } }) } });
  return { win, saved, added, listeners, status, press };
}

describe("analytics", () => {
  test("Cloudflare's script loads on the live site, with the site's token", () => {
    const p = page("https://engjobkit.com/jobs/#/skills/job-apply?company=Northwind");
    initAnalytics(p.win, "abc123");
    assert.equal(p.added.length, 1);
    assert.equal(p.added[0].src, "https://static.cloudflareinsights.com/beacon.min.js");
    assert.deepEqual(JSON.parse(p.added[0].attrs["data-cf-beacon"]), { token: "abc123" });
  });

  test("nothing loads without a token or away from the live site", () => {
    for (const [token, url] of [["", "https://engjobkit.com/"], ["abc123", "http://127.0.0.1:8765/"]]) {
      const p = page(url);
      initAnalytics(p.win, token);
      assert.deepEqual(p.added, [], url);
    }
  });

  test("a browser that opted out isn't counted, until it opts back in", () => {
    const p = page("https://engjobkit.com/privacy.html");
    initAnalytics(p.win, "abc123");
    assert.match(p.status.textContent, /are counted/);
    p.press("no");
    assert.equal(p.saved["engjobkit-analytics"], "no");
    assert.match(p.status.textContent, /opted out/);

    const next = page("https://engjobkit.com/", p.saved);
    initAnalytics(next.win, "abc123");
    assert.deepEqual(next.added, []);

    p.press("yes");
    assert.deepEqual(p.saved, {});
    const after = page("https://engjobkit.com/", p.saved);
    initAnalytics(after.win, "abc123");
    assert.equal(after.added.length, 1);
  });

  test("a choice made in another tab shows here", () => {
    const saved = {};
    const p = page("https://engjobkit.com/privacy.html", saved);
    initAnalytics(p.win, "abc123");
    saved["engjobkit-analytics"] = "no";
    p.listeners.storage({ key: "engjobkit-analytics" });
    assert.match(p.status.textContent, /opted out/);
  });
});
