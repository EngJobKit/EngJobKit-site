// JOB TRACKER MAIL EXPORT
//
// WHAT IT DOES
//   Finds your job-related emails in Gmail and saves a copy of them to your Google Drive, in one
//   file named like job-tracker-mail-26-9-1-to-26-9-30.json: the days of the oldest and newest
//   email inside (UTC). You download that file and import it on the Jobs page's Tracker, which
//   reads it in your browser.
//
// WHAT IT CAN ACCESS
//   The permissions come from appsscript.json, the project's settings file:
//     gmail.readonly  Read your mail. It can't send, change or delete email. The permission covers
//                     all your mail, but this script only fetches what your search (QUERY, in
//                     Search.gs) finds.
//     drive.file      Use only the Drive files this script creates. It can't see your other files.
//   It runs in your own Google account, contacts no other website or server, and runs only when
//   you run it (unless you add a trigger yourself).
//
// HOW TO USE IT
//   Put your search in Search.gs. Then, with this file open, choose exportJobMail in the toolbar
//   and press Run. The first time, Google asks you to approve the permissions above. If the log
//   says some emails are still to go, run it again: it carries on where it stopped, adding to the
//   same file. Once an export
//   is done, the next run saves everything your search finds again, old mail and new. Run
//   startOver to drop an unfinished export and begin again from the start.
//
// GOOD TO KNOW
//   The file holds each email in full, attachments included, so delete it from Drive and from
//   your computer once imported. Remove the script's access at any time at
//   https://myaccount.google.com/connections

// Limits that keep each run within what Google allows.
// Gmail allows each user 15,000 "quota units" a minute, and fetching one email costs 5: 3,000 a minute.
const EMAILS_PER_MINUTE = 2500;
const TIME_LIMIT_MS = 4.5 * 60 * 1000; // stop and save after 4.5 minutes (Apps Script stops a run at 6)
const RETRY_WAITS_MS = [15 * 1000, 30 * 1000, 60 * 1000]; // pauses before trying a failed fetch again

// ---------------------------------------------------------------------------------------------
// The two functions you run
// ---------------------------------------------------------------------------------------------

// Saves every email your search finds, oldest first, then reports in the log. A run that stops
// before the end leaves the rest for the next run.
function exportJobMail() {
  if (!QUERY) {
    // Stop here: to Gmail, an empty search means all your mail.
    throw new Error("There's no search yet. Copy Search.gs from the Get your mail page, paste it over " +
      "this project's Search.gs, save, and run this again.");
  }
  const startTime = Date.now();
  const timeLeft = () => TIME_LIMIT_MS - (Date.now() - startTime);

  let progress = loadProgress_();
  const resuming = progress.after > 0;
  console.log(resuming
    ? "Carrying on the unfinished export from where the last run stopped. (Run startOver to begin again instead.)"
    : "Starting a new export of every email your search finds.");
  console.log(`Searching Gmail for: ${QUERY}`);
  const ids = findEmailsToSave_(progress);
  console.log(resuming ? `Found ${ids.length} emails still to save.` : `Found ${ids.length} emails.`);
  if (ids.length === 0) {
    clearProgress_();
    console.log(resuming
      ? "Done: nothing was left to save. Download the job-tracker-mail file from your Drive and import it."
      : "Your search found no emails. To check it, paste the text between the quotes in Search.gs into Gmail's search box.");
    return;
  }

  const account = Gmail.Users.getProfile("me").emailAddress; // for the tracker's "Open in Gmail" links
  console.log(`Exporting from the Gmail account ${account}. The file goes to that account's Drive, in My Drive.`);
  console.log(`Downloading the emails, oldest first, up to ${EMAILS_PER_MINUTE} a minute (under Gmail's limit). ` +
    `Each run stops after ${TIME_LIMIT_MS / 60000} minutes and saves what it has.`);

  // This run's emails are collected here, then written to Drive at the end.
  const batch = [];
  let fileName = null;

  // Writes this run's emails to the export's one file: a new file, or the one earlier runs of this
  // export started, with these emails added at the end.
  function saveBatch() {
    if (batch.length === 0) return;
    let messages = batch;
    if (progress.fileId) {
      console.log("Reading the file earlier runs of this export started, to add to it...");
      messages = readExport_(progress.fileId).messages.concat(batch);
    }
    fileName = `job-tracker-mail-${dayOf_(messages[0])}-to-${dayOf_(messages[messages.length - 1])}.json`;
    console.log(`Saving ${messages.length} emails to ${fileName}...`);
    const fileId = saveFile_(progress.fileId, fileName, { kind: "engjobkit-gmail-export", account, messages });
    progress = saveProgress_(progress, batch, fileId); // only once the file holds them
    console.log(`Saved ${fileName} to your Drive (${batch.length} new in this run, ${messages.length} in all).`);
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
        if (wait >= timeLeft()) {
          console.log("Out of time for this run. Saving what it has.");
          break;
        }
        console.log(`Downloaded ${checkedCount} of ${ids.length}. Pausing ${Math.ceil(wait / 1000)} seconds ` +
          "to stay under Gmail's per-minute limit.");
        Utilities.sleep(wait);
        minuteStart = Date.now();
        fetchedThisMinute = 0;
      }
      if (timeLeft() <= 0) {
        console.log("Out of time for this run. Saving what it has.");
        break;
      }

      const email = fetchEmail_(id, timeLeft);
      fetchedThisMinute++;
      checkedCount++;
      if (checkedCount % 100 === 0) console.log(`Downloaded ${checkedCount} of ${ids.length}.`);
      if (email === null) {
        console.log(`Skipped email ${id}: it was deleted after the search found it.`);
        continue;
      }
      batch.push(email);
    }
  } finally {
    saveBatch(); // also when something went wrong, so the next run carries on from here
  }

  const leftCount = ids.length - checkedCount;
  if (leftCount > 0) {
    console.log(`Saved ${batch.length} emails. ${leftCount} still to go: run exportJobMail again, and it ` +
      "will add them to the same file.");
  } else {
    clearProgress_(); // so the next run exports everything again
    console.log(fileName
      ? `Done. Download ${fileName} from your Drive and import it.`
      : "Done: nothing was left to save. Download the job-tracker-mail file from your Drive and import it.");
  }
}

// Forgets how far an unfinished export got, so the next run starts from the beginning.
// It deletes no email and no file.
function startOver() {
  clearProgress_();
  console.log("The next run of exportJobMail will start from the beginning.");
}

// ---------------------------------------------------------------------------------------------
// Helpers. The "_" at the end of a name keeps a function out of the toolbar's list, as there's
// no reason to run it by itself.
// ---------------------------------------------------------------------------------------------

// How far an unfinished export got. It's kept in the script's own storage ("script properties"),
// and cleared when the export is done:
//   query   the search it was for. If QUERY has changed since, the export starts from scratch.
//   after   where the next search starts, as a time in seconds
//   recent  [id, time] of each email already saved from that time on, so it isn't saved twice
//   fileId  Drive's id for the export's file, which later runs add to
function loadProgress_() {
  const stored = PropertiesService.getScriptProperties().getProperty("state");
  const progress = stored ? JSON.parse(stored) : null;
  if (progress && progress.query === QUERY) return progress;
  return { query: QUERY, after: 0, recent: [], fileId: null };
}

function clearProgress_() {
  PropertiesService.getScriptProperties().deleteProperty("state");
}

// Records that `emails` (oldest first) are saved in the file `fileId`, and returns the new progress.
function saveProgress_(progress, emails, fileId) {
  const timeOf = (email) => Math.floor(Number(email.internalDate) / 1000);
  // Start the next search a second before the newest email saved, so mail that arrived in that
  // same second isn't missed. `recent` lists what's already saved from then on, to skip it.
  const after = timeOf(emails[emails.length - 1]) - 1;
  const recent = progress.recent
    .concat(emails.map((email) => [email.id, timeOf(email)]))
    .filter(([, time]) => time >= after);

  const updated = { query: QUERY, after, recent, fileId };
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

// Saves `contents` as a JSON file in your Drive (in My Drive): over the file `fileId` (renaming it
// to `fileName`), or as a new file when fileId is null. Returns the file's id.
function saveFile_(fileId, fileName, contents) {
  const text = JSON.stringify(contents);
  const blob = Utilities.newBlob(text, "application/json", fileName);
  if (fileId) return Drive.Files.update({ name: fileName }, fileId, blob).id;
  return Drive.Files.create({ name: fileName, mimeType: "application/json" }, blob).id;
}

// The contents of the export file `fileId`, which this script made.
function readExport_(fileId) {
  let content;
  try {
    content = Drive.Files.get(fileId, { alt: "media" });
  } catch (err) {
    throw new Error(`Couldn't read the file earlier runs of this export saved (${err.message}). If you ` +
      "deleted or moved it, run startOver, then exportJobMail, to begin the export again.");
  }
  // Drive hands back the file's text, or its bytes
  const text = typeof content === "string" ? content : Utilities.newBlob(content).getDataAsString();
  return JSON.parse(text);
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
      if (wait === undefined || wait >= timeLeft()) {
        console.log(`Gave up on email ${id}: ${err.message}`);
        throw err;
      }
      console.log(`Gmail refused email ${id} (${err.message}). Trying again in ${wait / 1000} seconds.`);
      Utilities.sleep(wait);
    }
  }
}
