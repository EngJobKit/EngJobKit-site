// JOB TRACKER MAIL EXPORT
//
// WHAT IT DOES
//   Finds your job-related emails in Gmail and saves a copy of them to your Google Drive, in files
//   named like job-tracker-mail-26-9-1-to-26-9-30-1.json: the days of the oldest and newest
//   email inside (UTC), then the file's number in that run. You download those files and import them
//   on the Jobs page's Tracker, which reads them in your browser.
//
// WHAT IT CAN ACCESS
//   The permissions come from appsscript.json, the other file you paste in:
//     gmail.readonly  Read your mail. It can't send, change or delete email. The permission covers
//                     all your mail, but this script only fetches what QUERY (below) finds.
//     drive.file      Use only the Drive files this script creates. It can't see your other files.
//   It runs in your own Google account, contacts no other website or server, and runs only when
//   you run it (unless you add a trigger yourself).
//
// HOW TO USE IT
//   Choose exportJobMail in the toolbar and press Run. The first time, Google asks you to approve
//   the permissions above. If the log says some emails are still to go, run it again. Later runs
//   save only new mail. Run startOver to make it forget that and export everything again.
//
// GOOD TO KNOW
//   The files hold each email in full, attachments included, so delete them from Drive and from
//   your computer once imported. Remove the script's access at any time at
//   https://myaccount.google.com/connections

// Which emails to export, as a Gmail search: paste it into Gmail's search box to see what it
// matches. The Jobs page writes it in from your settings, so to change it, change them there and
// paste this file again. If you edit it here instead, keep its "after:" date: later runs replace
// that date with the point the last run reached.
const QUERY = "__QUERY__";

// Limits that keep each run within what Google allows.
const EMAILS_PER_MINUTE = 90; // Gmail allows about 100 a minute
const TIME_LIMIT_MS = 4.5 * 60 * 1000; // stop and save after 4.5 minutes (Apps Script stops a run at 6)
const MAX_FILE_SIZE = 20 * 1000 * 1000; // start another file after about 20 MB of mail
const RETRY_WAITS_MS = [15 * 1000, 30 * 1000, 60 * 1000]; // pauses before trying a failed fetch again

// ---------------------------------------------------------------------------------------------
// The two functions you run
// ---------------------------------------------------------------------------------------------

// Saves the job emails that haven't been saved yet, oldest first, then reports in the log.
function exportJobMail() {
  const startTime = Date.now();
  const timeLeft = () => TIME_LIMIT_MS - (Date.now() - startTime);

  let progress = loadProgress_();
  const ids = findEmailsToSave_(progress);
  if (ids.length === 0) {
    console.log("No new mail since the last export.");
    return;
  }

  const account = Gmail.Users.getProfile("me").emailAddress; // for the tracker's "Open in Gmail" links
  let fileCount = 0;
  let savedCount = 0;

  // Emails are collected here, then written to Drive together as one file.
  let batch = [];
  let batchSize = 0;

  function saveBatch() {
    if (batch.length === 0) return;
    fileCount++;
    const from = dayOf_(batch[0]); // the batch is oldest first
    const to = dayOf_(batch[batch.length - 1]);
    const fileName = `job-tracker-mail-${from}-to-${to}-${fileCount}.json`;
    saveFile_(fileName, { kind: "engjobkit-gmail-export", account, messages: batch });
    progress = saveProgress_(progress, batch); // only once the file exists
    console.log(`Saved ${fileName} to your Drive (${batch.length} emails).`);
    savedCount += batch.length;
    batch = [];
    batchSize = 0;
  }

  // Fetch the emails one by one, keeping to Gmail's per-minute limit and the time limit.
  let checkedCount = 0;
  let minuteStart = startTime;
  let fetchedThisMinute = 0;
  try {
    for (const id of ids) {
      if (fetchedThisMinute === EMAILS_PER_MINUTE) {
        // This minute's allowance is used up: wait for the next minute, unless time is too short.
        const wait = Math.max(0, minuteStart + 60 * 1000 - Date.now());
        if (wait >= timeLeft()) break;
        Utilities.sleep(wait);
        minuteStart = Date.now();
        fetchedThisMinute = 0;
      }
      if (timeLeft() <= 0) break;

      const email = fetchEmail_(id, timeLeft);
      fetchedThisMinute++;
      checkedCount++;
      if (email === null) continue; // deleted since the search found it

      if (batchSize + email.raw.length > MAX_FILE_SIZE) saveBatch();
      batch.push(email);
      batchSize += email.raw.length;
    }
  } finally {
    saveBatch(); // also when something went wrong, so the next run carries on from here
  }

  const leftCount = ids.length - checkedCount;
  if (leftCount > 0) {
    console.log(`Saved ${savedCount} emails. ${leftCount} still to go: run exportJobMail again.`);
  } else {
    console.log(`Done: ${savedCount} emails saved. Download the job-tracker-mail files from your Drive and import them.`);
  }
}

// Forgets how far the export got, so the next run saves everything again.
// It deletes no email and no file.
function startOver() {
  PropertiesService.getScriptProperties().deleteProperty("state");
  console.log("The next run of exportJobMail will export everything again.");
}

// ---------------------------------------------------------------------------------------------
// Helpers. The "_" at the end of a name keeps a function out of the toolbar's list, as there's
// no reason to run it by itself.
// ---------------------------------------------------------------------------------------------

// How far earlier runs got. It's kept in the script's own storage ("script properties"):
//   query   the search it was for. If QUERY has changed since, the export starts from scratch.
//   after   where the next search starts, as a time in seconds
//   recent  [id, time] of each email already saved from that time on, so it isn't saved twice
function loadProgress_() {
  const stored = PropertiesService.getScriptProperties().getProperty("state");
  const progress = stored ? JSON.parse(stored) : null;
  if (progress && progress.query === QUERY) return progress;
  return { query: QUERY, after: 0, recent: [] };
}

// Records that `emails` (oldest first) are saved, and returns the new progress.
function saveProgress_(progress, emails) {
  const timeOf = (email) => Math.floor(Number(email.internalDate) / 1000);
  // Start the next search a second before the newest email saved, so mail that arrived in that
  // same second isn't missed. `recent` lists what's already saved from then on, to skip it.
  const after = timeOf(emails[emails.length - 1]) - 1;
  const recent = progress.recent
    .concat(emails.map((email) => [email.id, timeOf(email)]))
    .filter(([, time]) => time >= after);

  const updated = { query: QUERY, after, recent };
  PropertiesService.getScriptProperties().setProperty("state", JSON.stringify(updated));
  return updated;
}

// The ids of the emails to save this run, oldest first.
function findEmailsToSave_(progress) {
  // After the first run, search from where the last run got to instead of the original date.
  let search = QUERY;
  if (progress.after) search = QUERY.replace(/after:\S+/, `after:${progress.after}`);

  const alreadySaved = new Set(progress.recent.map(([id]) => id));
  const ids = listIds_(search).reverse(); // Gmail lists newest first
  return ids.filter((id) => !alreadySaved.has(id));
}

// The ids of every email a Gmail search finds, newest first. Gmail hands them out 500 at a time.
function listIds_(search) {
  const ids = [];
  const options = { q: search, maxResults: 500 };
  do {
    const page = Gmail.Users.Messages.list("me", options);
    for (const message of page.messages || []) ids.push(message.id);
    options.pageToken = page.nextPageToken; // empty after the last page
  } while (options.pageToken);
  return ids;
}

// The day an email arrived (in UTC), as year-month-day: 26-9-1 is 1 September 2026.
function dayOf_(email) {
  const date = new Date(Number(email.internalDate));
  const year = String(date.getUTCFullYear()).slice(2);
  return `${year}-${date.getUTCMonth() + 1}-${date.getUTCDate()}`;
}

// Saves `contents` as a JSON file in your Drive (in My Drive).
function saveFile_(fileName, contents) {
  const text = JSON.stringify(contents);
  const file = Utilities.newBlob(text, "application/json", fileName);
  Drive.Files.create({ name: fileName, mimeType: "application/json" }, file);
}

// One email, as it's saved in the file, or null if it has been deleted.
function fetchEmail_(id, timeLeft) {
  const message = getMessage_(id, timeLeft);
  if (message === null) return null;
  return {
    id: message.id, // Gmail's id for the email
    threadId: message.threadId, // and for its conversation
    labelIds: message.labelIds || [], // its labels, like INBOX or SENT
    internalDate: message.internalDate, // when it arrived, in milliseconds
    // The whole email: headers, text and attachments. It arrives as bytes, and is saved as text
    // (base64url), the form the Gmail API itself uses.
    raw: typeof message.raw === "string" ? message.raw : Utilities.base64EncodeWebSafe(message.raw),
  };
}

// Asks Gmail for one email, or returns null if it has been deleted. After any other error, such
// as asking too quickly, it waits and tries again (see RETRY_WAITS_MS), and gives up when out of
// retries or time.
function getMessage_(id, timeLeft) {
  for (let attempt = 0; ; attempt++) {
    try {
      return Gmail.Users.Messages.get("me", id, { format: "raw" });
    } catch (err) {
      if (/not found/i.test(err.message)) return null;
      const wait = RETRY_WAITS_MS[attempt];
      if (wait === undefined || wait >= timeLeft()) throw err;
      Utilities.sleep(wait);
    }
  }
}
