// The app's pages and their addresses.
//
// Inside the app every page has a route like "#/algo/problem/a05_coin_change/hints"; links in the
// content are written that way too. The public ones (problems, study pages, the lists) also have
// an address of their own, algorithms/coin-change/hints/, where the build writes an HTML file with
// the page's text (engjobkit/sitepages.py), so they can be found, shared and counted. The private
// ones (your sessions and reviews) exist only in this browser and stay behind "#" on the section's
// front page. Old "#/..." links to public pages still work: the app moves them to the address.
//
// engjobkit/urls.py is the same map for the build: keep the two in step (tests/js/routes.test.mjs
// checks that they agree). No DOM here, so Node can import it.

// "a05_coin_change" -> "coin-change". The app takes either form wherever it takes an id.
export const slugOf = (id) => id.replace(/^[a-z]\d+_/, "").replaceAll("_", "-");

const ID = "[\\w-]+";
const LEARN = { algo: "algorithms/learn/", design: "system-design/learn/" };
const LEARN_TRACK = { algorithms: "algo", "system-design": "design" };
const at = (section) => (section ? `#${section}` : "");

// [route pattern, its address]
const PUBLIC = [
  [/^#\/?$/, () => ""],
  [/^#\/coding$/, () => "coding/"],
  [new RegExp(`^#/problem/(${ID})(?:/(question|hints|reference))?$`), (id, view) => `coding/${slugOf(id)}/${{ question: "#question", hints: "hints/", reference: "solution/" }[view] ?? ""}`],
  [/^#\/algo$/, () => "algorithms/"],
  [new RegExp(`^#/algo/problem/(${ID})(?:/(question|hints|solution))?$`), (id, view) => `algorithms/${slugOf(id)}/${{ question: "#question", hints: "hints/", solution: "solution/" }[view] ?? ""}`],
  [/^#\/design$/, () => "system-design/"],
  [/^#\/design\/framework$/, () => "system-design/framework/"],
  [new RegExp(`^#/design/question/(${ID})(?:/(hints|reference))?$`), (id, view) => `system-design/${slugOf(id)}/${{ hints: "hints/", reference: "reference/" }[view] ?? ""}`],
  [new RegExp(`^#/(algo|design)/learn(?:/(${ID}))?(?:/(${ID}))?$`), (track, page, section) => `${LEARN[track]}${page ? `${page}/${at(section)}` : ""}`],
  [/^#\/behavioral$/, () => "behavioral/"],
  [new RegExp(`^#/behavioral/guide(?:/(${ID}))?$`), (section) => `behavioral/guide/${at(section)}`],
  [new RegExp(`^#/behavioral/question/(${ID})$`), (id) => `behavioral/${slugOf(id)}/`],
  [new RegExp(`^#/tech/(${ID})/files(?:/(.+))?$`), (slug, file) => `tech/${slug}/files/${at(file)}`],
  [new RegExp(`^#/tech(?:/(${ID}))?(?:/(${ID}))?$`), (slug, section) => `tech/${slug ? `${slug}/${at(section)}` : ""}`],
  [/^#\/history$/, () => "history/"],
  [/^#\/plan$/, () => "plan/"],
];

// A route's address relative to the section's front page, or null for a private one.
export function publicPath(route) {
  for (const [pattern, address] of PUBLIC) {
    const m = route.match(pattern);
    if (m) return address(...m.slice(1));
  }
  return null;
}

// The route at an address: `path` relative to the section's front page, `hash` with its "#".
export function routeAt(path, hash = "") {
  if (hash.startsWith("#/")) return hash;
  const parts = path.replace(/index\.html$/, "").split("/").filter(Boolean);
  const anchor = hash.slice(1);
  const section = anchor ? `/${anchor}` : "";
  const [top, name, view] = parts;
  if (!top) return "#/";
  if (["history", "plan"].includes(top) && !name) return `#/${top}`;
  if (LEARN_TRACK[top] && name === "learn") return `#/${LEARN_TRACK[top]}/learn${view ? `/${view}${section}` : ""}`;
  if (top === "system-design" && name === "framework") return "#/design/framework";
  if (top === "behavioral" && name === "guide") return `#/behavioral/guide${section}`;
  if (top === "tech" && name) return view === "files" ? `#/tech/${name}/files${section}` : `#/tech/${name}${section}`;
  const question = anchor === "question" ? "/question" : "";
  const list = {
    coding: ["#/coding", "#/problem", { hints: "/hints", solution: "/reference" }],
    algorithms: ["#/algo", "#/algo/problem", { hints: "/hints", solution: "/solution" }],
    "system-design": ["#/design", "#/design/question", { hints: "/hints", reference: "/reference" }],
    behavioral: ["#/behavioral", "#/behavioral/question", {}],
    tech: ["#/tech"],
  }[top];
  if (!list) return `#/${parts.join("/")}`; // no such page: the router says so
  if (!name) return list[0];
  return `${list[1]}/${name}${view ? list[2][view] ?? `/${view}` : top === "coding" || top === "algorithms" ? question : ""}`;
}
