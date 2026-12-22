// Eng Job Kit's practice section: a single-page app. This file is the router and the front page.
// The tracks are in coding.js, algo.js, design.js and behavioral.js, the study pages in learn.js,
// the tech projects' file browser in files.js, History in history.js, interview plans in plan.js,
// and what they share in common.js.

import {
  $app, $modalRoot, api, currentRoute, esc, fmtClock, go, hrefOf, loadMonaco, plural, routeOf,
  topnav, watchPage,
} from "./common.js";
import { algoTrackCard, renderAlgoHome, renderAlgoProblem, renderAlgoReview, renderAlgoSession } from "./algo.js";
import {
  behavioralTrackCard, renderBehavioralHome, renderBehavioralQuestion, renderBehavioralReview, renderBehavioralSession,
} from "./behavioral.js";
import { renderCodingHome, renderCodingProblem, renderReview, renderSession } from "./coding.js";
import {
  designTrackCard, renderDesignHome, renderDesignQuestion, renderDesignReview, renderDesignSession, renderFramework,
} from "./design.js";
import { renderFiles } from "./files.js";
import { nextUpSection, renderHistory } from "./history.js";
import { renderLearn, techTrackCard } from "./learn.js";
import { renderPlans } from "./plan.js";
import { publicPath } from "./routes.js";

// ---------------------------------------------------------------- router
// [route pattern, page, what to load first]. The captured groups are passed to the page. A page
// may return its cleanup, which may have a `stay(route)`: called for the next route, it says
// whether the page took care of it without being drawn again.
const ID = "([\\w-]+)";
const ROUTES = [
  [/^#\/?$/, renderHome],
  [/^#\/coding$/, renderCodingHome],
  [/^#\/session\/(\d+)$/, (id) => renderSession(Number(id)), loadMonaco],
  [/^#\/review\/(\d+)$/, (id) => renderReview(Number(id))],
  [new RegExp(`^#/problem/${ID}(?:/(question|hints|reference))?$`), renderCodingProblem],
  [/^#\/history$/, renderHistory],
  [/^#\/plan(?:\?app=(.+))?$/, renderPlans],
  [/^#\/design$/, renderDesignHome],
  [/^#\/design\/framework$/, renderFramework],
  [/^#\/design\/session\/(\d+)$/, (id) => renderDesignSession(Number(id))],
  [/^#\/design\/review\/(\d+)$/, (id) => renderDesignReview(Number(id))],
  [new RegExp(`^#/design/question/${ID}(?:/(hints|reference))?$`), renderDesignQuestion],
  [/^#\/algo$/, renderAlgoHome],
  [/^#\/algo\/session\/(\d+)$/, (id) => renderAlgoSession(Number(id)), loadMonaco],
  [/^#\/algo\/review\/(\d+)$/, (id) => renderAlgoReview(Number(id))],
  [new RegExp(`^#/algo/problem/${ID}(?:/(question|hints|solution))?$`), renderAlgoProblem],
  [new RegExp(`^#/(design|algo)/learn(?:/${ID})?(?:/${ID})?$`), renderLearn],
  [/^#\/behavioral$/, renderBehavioralHome],
  [/^#\/behavioral\/session\/(\d+)$/, (id) => renderBehavioralSession(Number(id))],
  [/^#\/behavioral\/review\/(\d+)$/, (id) => renderBehavioralReview(Number(id))],
  [new RegExp(`^#/behavioral/question/${ID}$`), renderBehavioralQuestion],
  [new RegExp(`^#/behavioral/guide(?:/${ID})?$`), (section) => renderLearn("behavioral", "guide", section)],
  // Before the next route, which would take "files" for a section id.
  [new RegExp(`^#/tech/${ID}/files(?:/(.+))?$`), renderFiles],
  [new RegExp(`^#/tech(?:/${ID})?(?:/${ID})?$`), (slug, section) => renderLearn("tech", slug, section)],
];

let latest = 0; // counts navigations, so one that's overtaken is dropped
let overtaken = () => {}; // tells the navigation being drawn that a newer one is waiting
let drawing = Promise.resolve(); // one at a time: a page's cleanup finishes before the next page draws
let cleanup = null; // the page on screen's
let first = true;
let saveScroll = null; // timer

function navigate() {
  const mine = ++latest;
  clearTimeout(saveScroll);
  overtaken();
  drawing = drawing.then(() => (mine === latest ? draw(mine) : undefined)).catch((err) => console.error(err));
}

async function draw(mine) {
  const route = currentRoute();
  const address = publicPath(route);
  const prerendered = first && address !== null && !location.hash.startsWith("#/");
  // An old "#/..." link to a page that has an address of its own now.
  if (address !== null && location.hash.startsWith("#/")) history.replaceState(history.state, "", hrefOf(route));
  const y = history.state?.y; // where you were on this page, when you come back to it

  if (!first && cleanup?.stay?.(route)) {
    if (y != null) window.scrollTo(0, y);
    return;
  }
  const slow = setTimeout(() => document.body.classList.add("is-loading"), 200);
  try {
    if (cleanup) { const done = cleanup; cleanup = null; await done(); }
    $modalRoot.innerHTML = "";
    const [, page, needs, args] = match(route);
    if (needs) {
      await Promise.race([needs(), new Promise((resolve) => { overtaken = resolve; })]);
      if (mine !== latest) return;
    }
    const done = await page(...args);
    if (typeof done === "function") cleanup = done;
  } catch (err) {
    $app.innerHTML = `${topnav("")}<main class="page"><h1>That didn't open</h1><div class="callout bad">${esc(err.message)}</div>
      <a href="#/">Back to interview practice</a></main>`;
  } finally {
    clearTimeout(slow);
    document.body.classList.remove("is-loading");
  }
  arrive(route, { keepTitle: prerendered, y });
  first = false;
}

function match(route) {
  for (const [pattern, page, needs] of ROUTES) {
    const m = route.match(pattern);
    if (m) return [pattern, page, needs, m.slice(1)];
  }
  throw new Error("There's no page at this address.");
}

// The parts of opening a page that the browser does for a site without a router: the tab's title,
// where the page is scrolled to, and where the keyboard and screen readers start.
function arrive(route, { keepTitle, y }) {
  const session = $app.querySelector(".session");
  const heading = $app.querySelector(session ? ".session-bar .title" : "h1");
  if (heading && !keepTitle) document.title = `${heading.textContent.trim()} · Eng Job Kit`;
  // What a phone's share button sends.
  const canonical = document.querySelector('link[rel="canonical"]');
  if (canonical && !keepTitle) canonical.href = new URL(hrefOf(publicPath(route) === null ? "#/" : route), location.origin).href;
  if (first) history.scrollRestoration = "manual";
  if (y != null) window.scrollTo(0, y);
  else if (!location.hash || location.hash.startsWith("#/")) window.scrollTo(0, 0);
  else if (location.hash === "#question") document.getElementById("question")?.scrollIntoView();
  if (!first && !session && heading) {
    heading.tabIndex = -1;
    heading.focus({ preventScroll: true });
  }
}

window.addEventListener("popstate", navigate);
window.addEventListener("engjobkit-route", navigate);
window.addEventListener("scroll", () => {
  clearTimeout(saveScroll);
  saveScroll = setTimeout(() => history.replaceState({ ...history.state, y: window.scrollY }, ""), 300);
}, { passive: true });

// Links inside the app change the page without loading it again. Clicks that open a new tab,
// downloads and links that leave the app are the browser's.
document.addEventListener("click", (e) => {
  if (e.defaultPrevented || e.button !== 0 || e.ctrlKey || e.metaKey || e.shiftKey || e.altKey) return;
  const a = e.target.closest("a[href]");
  if (!a || typeof a.href !== "string" || a.target || a.hasAttribute("download")) return;
  const route = routeOf(a.href);
  if (route === null) return;
  e.preventDefault();
  go(route);
});

// ---------------------------------------------------------------- front page: pick a track
async function renderHome() {
  const [coding, codingActive, ...cards] = await Promise.all([
    api("GET", "/api/problems"), api("GET", "/api/active"), algoTrackCard(), designTrackCard(),
    behavioralTrackCard(), techTrackCard(),
  ]);
  const next = await nextUpSection();
  const active = codingActive.session;
  const attempts = coding.problems.reduce((sum, p) => sum + p.attempts, 0);
  const status = active
    ? `<span class="chip good">In progress: ${esc(active.problem.title)} · ${active.timer.paused ? "paused"
      : active.timer.overtime ? "overtime" : `${fmtClock(active.timer.remaining)} left`}</span>`
    : `<span class="faint">${attempts ? `${plural(attempts, "attempt")} so far` : "No attempts yet"}</span>`;

  $app.innerHTML = `${topnav("home")}<main class="page">
    <h1>Interview practice</h1>
    <p class="lead">Timed rounds run like the real ones, with a review after each one.</p>
    ${next}
    <div class="track-grid">
      <a class="track-card" href="#/coding">
        <div class="track-head"><span class="track-mark">&lt;/&gt;</span><h2>Coding assessment</h2></div>
        <p>One problem in four levels, in Python, Java or C++. Pass every shown and hidden test to unlock the next.</p>
        <ul class="track-facts"><li>${plural(coding.problems.length, "problem")}</li><li>${coding.time_limit / 60} min</li><li>auto-graded</li></ul>
        <div class="track-foot">${status}<span class="track-cta">Open →</span></div>
      </a>
      ${cards.join("")}
    </div>
  </main>`;
}

// ---------------------------------------------------------------- start
// Changing the address changes what a relative link means, so the page's own (the footer's) become
// absolute first.
document.querySelectorAll(".site-footer a").forEach((a) => a.setAttribute("href", a.href));
watchPage();
navigate();
