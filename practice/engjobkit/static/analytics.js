// Cloudflare Web Analytics: counts visits on the live site, without cookies. Every page of the
// site loads this file. It loads Cloudflare's script on engjobkit.com only, unless this browser
// opted out on the privacy page, and runs that page's opt-out buttons.
//
// Cloudflare's script reports a page's address without anything after ? or #, again each time the
// practice app moves to a new address. So the dashboard shows which problems and study pages are
// opened (/practice/algorithms/coin-change/), while sessions and reviews (#/... on /practice/) and
// every Jobs route, with the company names, roles and job links some carry, stay in the browser.
//
// The privacy page (home/privacy.html) says what is collected: keep the two in step.

export const TOKEN = "7d687330c5cf48e385ed72c9029c239a"; // the site's token from Cloudflare (Web Analytics > Manage site); empty turns it off
const HOST = "engjobkit.com";
const BEACON = "https://static.cloudflareinsights.com/beacon.min.js";
const OPT_OUT_KEY = "engjobkit-analytics"; // localStorage: "no" once this browser opts out
const STATUS = {
  counted: "Visits from this browser are counted.",
  out: "You opted out: visits from this browser aren't counted.",
};

// ---------------------------------------------------------------- opting out
const unsaved = new WeakMap(); // by window: the choice, when the browser refuses storage

function optedOut(win) {
  if (unsaved.has(win)) return unsaved.get(win);
  try { return win.localStorage.getItem(OPT_OUT_KEY) === "no"; } catch { return false; }
}

function setOptedOut(win, out) {
  try {
    if (out) win.localStorage.setItem(OPT_OUT_KEY, "no"); else win.localStorage.removeItem(OPT_OUT_KEY);
    unsaved.delete(win);
  } catch {
    unsaved.set(win, out); // it lasts until the page is left
  }
}

const showStatus = (win) => {
  for (const el of win.document.querySelectorAll("[data-analytics-status]")) {
    el.textContent = STATUS[optedOut(win) ? "out" : "counted"];
  }
};

// ---------------------------------------------------------------- Cloudflare's script
function load({ document }, token) {
  const tag = document.createElement("script");
  tag.defer = true;
  tag.src = BEACON;
  tag.setAttribute("data-cf-beacon", JSON.stringify({ token }));
  document.body.append(tag);
}

export function initAnalytics(win = window, token = TOKEN) {
  // Opting out takes effect from the next page: Cloudflare's script can't be stopped once loaded.
  win.document.addEventListener("click", (e) => {
    const answer = e.target.closest?.("[data-analytics]")?.dataset.analytics;
    if (!answer) return;
    setOptedOut(win, answer === "no");
    showStatus(win);
  });
  win.addEventListener("storage", (e) => { if (e.key === OPT_OUT_KEY || e.key === null) showStatus(win); });
  showStatus(win);
  if (token && win.location.hostname === HOST && !optedOut(win)) load(win, token);
}

globalThis.window?.addEventListener("DOMContentLoaded", () => initAnalytics());
