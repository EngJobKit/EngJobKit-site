// Job tracker mail export. It runs in your own Google account (script.google.com), reads your job
// mail (read-only) and saves it to your Drive as JSON files for the Jobs page to import.
//
// Run exportJobMail. Run it again whenever you like: it saves only the mail that's new since the
// last run. Run startOver to make it forget that and export everything again.

const QUERY = "__QUERY__"; // the Gmail search: the Jobs page writes it in from your settings

const PER_MINUTE = 90; // Gmail allows about 100 full messages a minute
const RUN_MS = 4.5 * 60 * 1000; // stop and save in good time for Apps Script's 6-minute limit
const FILE_CHARS = 20 * 1000 * 1000; // start another file after about 20 MB of mail

function exportJobMail() {
  const started = Date.now();
  const timeLeft = () => RUN_MS - (Date.now() - started);
  const props = PropertiesService.getScriptProperties();
  // after: where the next search starts (in seconds). recent: [id, seconds] of mail already saved
  // from that point on. A changed search starts from the beginning.
  let state = JSON.parse(props.getProperty("state") || "null");
  if (!state || state.query !== QUERY) state = { query: QUERY, after: 0, recent: [] };

  const done = new Set(state.recent.map(([id]) => id));
  // a later run swaps the search's first day for the point the last run reached
  const search = state.after ? QUERY.replace(/after:\S+/, `after:${state.after}`) : QUERY;
  const todo = listIds_(search).reverse().filter((id) => !done.has(id)); // oldest first
  if (!todo.length) {
    console.log("No new mail since the last export.");
    return;
  }

  const account = Gmail.Users.getProfile("me").emailAddress;
  const stamp = new Date().toISOString().slice(0, 19).replace(/[T:]/g, "-");
  let batch = [];
  let chars = 0;
  let files = 0;
  let saved = 0;

  const save = () => {
    if (!batch.length) return;
    const name = `job-tracker-mail-${stamp}-${++files}.json`;
    const text = JSON.stringify({ kind: "swe-prac-gmail-export", account, messages: batch });
    Drive.Files.create({ name, mimeType: "application/json" }, Utilities.newBlob(text, "application/json", name));
    // Only now that the file exists, remember how far this got.
    const seconds = (m) => Math.floor(Number(m.internalDate) / 1000);
    const after = seconds(batch[batch.length - 1]) - 1;
    const recent = state.recent.concat(batch.map((m) => [m.id, seconds(m)])).filter(([, s]) => s >= after);
    state = { query: QUERY, after, recent };
    props.setProperty("state", JSON.stringify(state));
    saved += batch.length;
    console.log(`Saved ${name} to your Drive (${batch.length} emails).`);
    batch = [];
    chars = 0;
  };

  let looked = 0;
  let minuteStart = started;
  let thisMinute = 0;
  try {
    for (const id of todo) {
      if (thisMinute === PER_MINUTE) {
        const wait = Math.max(0, minuteStart + 60 * 1000 - Date.now());
        if (wait >= timeLeft()) break;
        Utilities.sleep(wait);
        minuteStart = Date.now();
        thisMinute = 0;
      }
      if (timeLeft() <= 0) break;
      const m = getMessage_(id, timeLeft);
      thisMinute++;
      looked++;
      if (!m) continue;
      // `raw` is bytes here; the file holds it as base64url text, as the Gmail REST API does.
      const raw = typeof m.raw === "string" ? m.raw : Utilities.base64EncodeWebSafe(m.raw);
      if (chars + raw.length > FILE_CHARS) save();
      batch.push({ id: m.id, threadId: m.threadId, labelIds: m.labelIds || [], internalDate: m.internalDate, raw });
      chars += raw.length;
    }
  } finally {
    save(); // after an error too, so the next run carries on from here
  }

  const left = todo.length - looked;
  console.log(left
    ? `Saved ${saved} emails. ${left} still to go: run exportJobMail again.`
    : `Done: ${saved} emails saved. Download the job-tracker-mail files from your Drive and import them.`);
}

// Forget what has been exported, so the next run saves everything again.
function startOver() {
  PropertiesService.getScriptProperties().deleteProperty("state");
  console.log("The next run of exportJobMail will export everything again.");
}

// The ids of every message the search finds, newest first.
function listIds_(q) {
  const ids = [];
  const options = { q, maxResults: 500 };
  do {
    const page = Gmail.Users.Messages.list("me", options);
    for (const m of page.messages || []) ids.push(m.id);
    options.pageToken = page.nextPageToken;
  } while (options.pageToken);
  return ids;
}

// One message in full, or null if it has been deleted. Waits out rate limits and passing errors.
function getMessage_(id, timeLeft) {
  for (let attempt = 0; ; attempt++) {
    try {
      return Gmail.Users.Messages.get("me", id, { format: "raw" });
    } catch (err) {
      if (/not found/i.test(err.message)) return null;
      const wait = 15 * 1000 * 2 ** attempt;
      if (attempt >= 3 || wait >= timeLeft()) throw err;
      Utilities.sleep(wait);
    }
  }
}
