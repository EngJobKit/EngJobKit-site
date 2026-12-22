// The Jobs section's router. Routes:
//   #/                     the application tracker
//   #/skills[/<id>][?…]    the AI skills, optionally scrolled to one and prefilled (company, role, app)
//   #/gmail                Get your mail: the export script, settings and your data
//   #/shortlist            Shortlist: upload what the job-find skill saved, then pick what to apply to
//                          (linked from that skill's card, not the nav; #/finder is its old address)
//   #/open                 Open jobs: how employers get a position posted here (linked from the
//                          landing page, not the nav, while there are no positions)

import { renderOpenJobs } from "./open.js";
import { renderGmail } from "./setup.js";
import { renderShortlist } from "./shortlist.js";
import { renderSkills } from "./skills.js";
import { renderTracker, rescan } from "./tracker.js";
import { toast } from "./ui.js";

let leave = null; // cleanup for the page on screen

async function route() {
  const [path, query = ""] = location.hash.replace(/^#/, "").split("?");
  const parts = path.split("/").filter(Boolean);
  const params = new URLSearchParams(query);
  const prev = leave;
  leave = null;
  prev?.();
  try {
    if (parts[0] === "skills") {
      document.title = "AI skills · Eng Job Kit";
      await renderSkills(parts[1], params);
    } else if (parts[0] === "gmail") {
      document.title = "Get your mail · Eng Job Kit";
      await renderGmail(rescan);
      scrollTo(0, 0);
    } else if (parts[0] === "shortlist" || parts[0] === "finder") {
      document.title = "Shortlist · Eng Job Kit";
      leave = await renderShortlist();
      scrollTo(0, 0);
    } else if (parts[0] === "open") {
      document.title = "Open jobs · Eng Job Kit";
      renderOpenJobs();
      scrollTo(0, 0);
    } else {
      document.title = "Application tracker · Eng Job Kit";
      leave = await renderTracker();
    }
  } catch (err) {
    console.error(err);
    toast(`Something went wrong: ${err.message}`, "bad");
  }
}

addEventListener("hashchange", route);
route();
