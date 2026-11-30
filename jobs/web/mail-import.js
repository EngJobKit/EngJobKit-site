// Getting mail into the tracker. An Apps Script in your own Google account (your copy of
// apps-script/, made on the Get your mail page) saves it to your Drive as files of Gmail API
// messages. This reads those files, and the page's own backups.

import { py as runPython } from "./python.js";
import * as browserStore from "./store.js";

export const EXPORT_KIND = "engjobkit-gmail-export";
const BATCH = 25;

// The shared Apps Script project that visitors copy. It holds the files in apps-script/ as they
// are (jobs/README.md says how to make and update it).
export const TEMPLATE_URL =
  "https://script.google.com/home/projects/1y_uYtX-10scb6txzPFMnPE0UewXmdH8ZIzN8z6RYlcqYtaJTgQm9PA_P";

// The Search.gs to paste into your copy: the file with your Gmail search written in.
export const buildSearchFile = (template, query) =>
  template.replace('const QUERY = "";', () => `const QUERY = ${JSON.stringify(query)};`);

// Reads each file into this browser; emails already here are replaced, not repeated.
// onProgress({done, total}) as an export's emails are read. Returns {added, unreadable}: new emails,
// and emails that couldn't be parsed. A file that can't be imported throws; those before it stay in.
export async function importFiles(files, { onProgress = () => {}, py = runPython, store = browserStore } = {}) {
  let added = 0;
  let unreadable = 0;
  for (const file of files) {
    let data;
    try {
      data = JSON.parse(await file.text());
    } catch (err) {
      if (!(err instanceof SyntaxError)) throw err;
      throw new Error(`${file.name} isn't a complete JSON file. Download it again.`);
    }
    if (data?.kind !== EXPORT_KIND) {
      added += await store.importAll(data);
      continue;
    }
    const messages = Array.isArray(data.messages) ? data.messages : [];
    const known = await store.messageIds();
    for (let i = 0; i < messages.length; i += BATCH) {
      onProgress({ done: i, total: messages.length });
      const out = await py("parse", { account: data.account || "", messages: messages.slice(i, i + BATCH) });
      await store.putMessages(out.messages);
      added += out.messages.filter((m) => !known.has(m.id)).length;
      unreadable += out.errors.length;
    }
    const run = (await store.getKV("run")) ?? {};
    await store.setKV("run", { ...run, account: data.account || run.account, imported_at: new Date().toISOString() });
  }
  return { added, unreadable };
}
