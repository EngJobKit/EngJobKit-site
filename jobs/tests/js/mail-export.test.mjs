// The whole mail path short of Google itself: the Apps Script (Code.gs and Search.gs) against
// stand-ins for the Gmail, Drive and properties services, then its files imported the way the page
// imports them, with the tracker's Python in Pyodide.
import assert from "node:assert/strict";
import { before, test } from "node:test";
import vm from "node:vm";
import { apiMessage, day, importSite, readJobsText, tracker } from "./harness.mjs";

let call;
let code;
let search;
let buildSearchFile;
let importFiles;
let TEMPLATE_URL;
before(async () => {
  call = await tracker();
  code = await readJobsText("apps-script/Code.gs");
  search = await readJobsText("apps-script/Search.gs");
  ({ buildSearchFile, importFiles, TEMPLATE_URL } = await importSite("jobs/mail-import.js"));
});

const mail = (n, extra = {}) => apiMessage({ id: `a${n}`, from: "jobs@acme.example", subject: `Update ${n}`,
  body: "We received your application for Backend Engineer at Acme.", when: day(2026, 10, 1) + n * 60_000, ...extra });
const many = (n) => Array.from({ length: n }, (_, i) => mail(i + 1));

// A Google account: its mailbox, its Drive, the script's saved properties, and a clock that only
// moves when the script sleeps or fetches.
function account(messages = []) {
  const g = { messages, files: [], props: new Map(), logs: [], searches: [], gets: [], slept: [],
    clock: day(2026, 11, 1), perGet: 0, failGet: () => null, failCreate: () => null };
  g.run = (fn = "exportJobMail", query = "after:2026/09/30 (application)") => {
    class FakeDate extends Date {
      constructor(...a) { super(...(a.length ? a : [g.clock])); }
      static now() { return g.clock; }
    }
    const context = vm.createContext({
      Date: FakeDate,
      console: { log: (s) => g.logs.push(s) },
      PropertiesService: { getScriptProperties: () => ({
        getProperty: (k) => g.props.get(k) ?? null,
        setProperty: (k, v) => {
          assert.ok(v.length <= 9000, "a script property holds at most 9 KB");
          g.props.set(k, v);
        },
        deleteProperty: (k) => g.props.delete(k),
      }) },
      Utilities: {
        sleep: (ms) => { g.slept.push(ms); g.clock += ms; },
        base64EncodeWebSafe: (bytes) => Buffer.from(Int8Array.from(bytes).buffer).toString("base64").replace(/\+/g, "-").replace(/\//g, "_"),
        newBlob: (data) => ({ text: data,
          getDataAsString: () => Buffer.from(Int8Array.from(data).buffer).toString("utf8") }),
      },
      Gmail: { Users: {
        getProfile: () => ({ emailAddress: "candidate@example.com" }),
        Messages: {
          // newest first, two to a page; "after:<seconds>" is honoured, the rest of the search matches all
          list: (user, { q, pageToken }) => {
            g.searches.push(q);
            const after = Number(/after:(\d+)(?!\S)/.exec(q)?.[1] ?? 0);
            const found = g.messages.filter((m) => Number(m.internalDate) / 1000 > after)
              .sort((a, b) => b.internalDate - a.internalDate);
            const from = Number(pageToken || 0);
            return { messages: found.slice(from, from + 2).map((m) => ({ id: m.id })),
              ...(from + 2 < found.length ? { nextPageToken: String(from + 2) } : {}) };
          },
          // like Apps Script, `raw` comes back as signed bytes
          get: (user, id, { format }) => {
            assert.equal(format, "raw");
            const err = g.failGet(id);
            if (err) throw new Error(`API call to gmail.users.messages.get failed with error: ${err}`);
            g.gets.push(id);
            g.clock += g.perGet;
            const m = g.messages.find((x) => x.id === id);
            return { ...m, raw: [...new Int8Array(Buffer.from(m.raw, "base64url"))] };
          },
        },
      } },
      // My Drive; a file read back comes as text, or as signed bytes when g.readAsBytes is set
      Drive: { Files: {
        create: (meta, blob) => {
          const err = g.failCreate();
          if (err) throw new Error(err);
          const file = { id: `file${g.files.length + 1}`, name: meta.name, content: blob.text };
          file.text = async () => file.content;
          g.files.push(file);
          return { id: file.id, name: file.name };
        },
        update: (meta, id, blob) => {
          const err = g.failCreate();
          if (err) throw new Error(err);
          const file = g.files.find((f) => f.id === id);
          if (!file) throw new Error(`File not found: ${id}`);
          Object.assign(file, { name: meta.name ?? file.name, content: blob.text });
          return { id, name: file.name };
        },
        get: (id, { alt }) => {
          assert.equal(alt, "media");
          const file = g.files.find((f) => f.id === id);
          if (!file) throw new Error(`File not found: ${id}`);
          return g.readAsBytes ? [...new Int8Array(Buffer.from(file.content))] : file.content;
        },
      } },
    });
    // the project's two script files; a null query is a fresh copy, with no search pasted yet
    vm.runInContext(code, context);
    vm.runInContext(query === null ? search : buildSearchFile(search, query), context);
    context[fn]();
  };
  g.exported = async () => (await Promise.all(g.files.map(async (f) => JSON.parse(await f.text()).messages))).flat();
  g.ids = async () => (await g.exported()).map((m) => m.id);
  return g;
}

// The browser's IndexedDB, in memory.
function memoryStore() {
  const messages = new Map();
  const kv = new Map();
  return { messages, kv,
    messageIds: async () => new Set(messages.keys()),
    putMessages: async (list) => { for (const m of list) messages.set(m.id, m); },
    getKV: async (k) => kv.get(k) ?? null,
    setKV: async (k, v) => { kv.set(k, v); },
    importAll: async (data) => {
      if (!Array.isArray(data?.messages)) throw new Error("No emails in that file.");
      for (const m of data.messages) messages.set(m.id, m);
      return data.messages.length;
    },
  };
}
const py = async (op, payload) => call(op, payload);

test("the page writes the search into Search.gs, quotes and all", () => {
  const query = call("query", { since: "2026-10-01", terms: 'interview OR "next steps" OR $& OR a\\b' });
  const context = vm.createContext({});
  assert.equal(vm.runInContext(`${buildSearchFile(search, query)}\nQUERY`, context), query);
});

test("a copy with no search yet exports nothing", () => {
  const g = account(many(2));
  assert.throws(() => g.run("exportJobMail", null), /no search yet/);
  assert.deepEqual([g.searches, g.files], [[], []]);
});

test("the setup page links to the template to copy", () => {
  // no "/u/<number>/" in it: that picks one of your own signed-in accounts, which visitors don't share
  assert.match(TEMPLATE_URL, /^https:\/\/script\.google\.com\/home\/projects\/[\w-]+$/);
});

test("the script's files import as the tracker's emails", async () => {
  const g = account([
    mail(1, { subject: "Thank you for applying to Acme" }),
    mail(2, { subject: "Acme interview", from: "recruiter@acme.example",
      body: "Thanks for your application. We would like to schedule an interview with you for the Backend Engineer role. Café?" }),
    mail(3),
  ]);
  g.run();
  assert.equal(g.files.length, 1);
  assert.equal(g.files[0].name, "job-tracker-mail-26-10-1-to-26-10-1.json"); // the mail's days, not the run's
  assert.deepEqual(await g.ids(), ["a1", "a2", "a3"]); // oldest first, across pages
  assert.equal(g.logs.at(-1), "Done. Download job-tracker-mail-26-10-1-to-26-10-1.json from your Drive and import it.");

  const store = memoryStore();
  assert.deepEqual(await importFiles(g.files, { py, store }), { added: 3, unreadable: 0 });
  assert.equal(store.kv.get("run").account, "candidate@example.com");
  assert.ok(store.kv.get("run").imported_at);
  const m2 = store.messages.get("a2");
  assert.equal(m2.from, "recruiter@acme.example");
  assert.match(m2.body, /schedule an interview.*Café\?/);
  assert.match(m2.url, /authuser=candidate@example\.com#all\/thread-f:\d+$/);
  const { applications } = call("scan", { messages: [...store.messages.values()], settings: {} });
  assert.deepEqual(applications.map((a) => [a.company, a.position]), [["Acme", "Backend Engineer"]]);

  // the same file again changes nothing
  assert.deepEqual(await importFiles(g.files, { py, store }), { added: 0, unreadable: 0 });
  assert.equal(store.messages.size, 3);
});

test("each finished export saves all the mail again, old and new", async () => {
  const g = account(many(3));
  g.run();
  g.messages.push(mail(4), mail(5));
  g.run();
  assert.equal(g.searches.at(-1), "after:2026/09/30 (application)"); // the whole search, not from the last run
  assert.equal(g.files.length, 2);
  assert.deepEqual(await g.ids(), ["a1", "a2", "a3", "a1", "a2", "a3", "a4", "a5"]);
  assert.ok(g.logs.includes("Saved job-tracker-mail-26-10-1-to-26-10-1.json to your Drive (5 new in this run, 5 in all)."));
});

test("a search that finds nothing says so", () => {
  const g = account([]);
  g.run();
  assert.match(g.logs.at(-1), /^Your search found no emails/);
  assert.deepEqual(g.files, []);
});

test("mail from the same second as where a run stopped is neither missed nor repeated", async () => {
  const when = day(2026, 10, 2);
  const g = account([mail(1, { when }), mail(2, { when: when + 500 })]);
  g.failGet = (id) => (id === "a2" ? "Backend Error" : null);
  assert.throws(() => g.run(), /Backend Error/);
  g.failGet = () => null;
  g.run();
  assert.equal(g.files.length, 1);
  assert.deepEqual(await g.ids(), ["a1", "a2"]);
});

test("a changed search, or startOver, drops an unfinished export", async () => {
  const g = account(many(4));
  g.failGet = (id) => (id === "a3" ? "Backend Error" : null);
  assert.throws(() => g.run(), /Backend Error/);
  g.failGet = () => null;
  g.run("exportJobMail", "after:2026/08/31 (application)");
  assert.deepEqual(await g.ids(), ["a1", "a2", "a1", "a2", "a3", "a4"]);

  g.failGet = (id) => (id === "a3" ? "Backend Error" : null);
  assert.throws(() => g.run(), /Backend Error/);
  g.failGet = () => null;
  g.run("startOver");
  g.run();
  assert.deepEqual((await g.ids()).slice(6), ["a1", "a2", "a1", "a2", "a3", "a4"]);
});

test("a fast export stays under Gmail's per-minute limit", async () => {
  const g = account(many(6000));
  g.run();
  assert.equal(g.gets.length, 6000);
  assert.deepEqual(g.slept, [60_000, 60_000]); // 2,500 a minute
  assert.equal(g.files.length, 1);
  assert.equal((await g.ids()).length, 6000);
});

test("an export too long for one run carries on over several runs, into one file", async () => {
  const g = account(many(600));
  g.perGet = 1000;
  const start = g.clock;
  g.run();
  assert.ok(g.clock - start < 6 * 60_000);
  assert.equal(g.gets.length, 270); // one a second for four and a half minutes
  assert.match(g.logs.at(-1), /270 emails\. 330 still to go: run exportJobMail again/);
  g.readAsBytes = true; // however Drive hands the file back
  g.run();
  g.run();
  assert.equal(g.files.length, 1);
  assert.equal(g.files[0].name, "job-tracker-mail-26-10-1-to-26-10-1.json");
  assert.deepEqual(await g.ids(), g.messages.map((m) => m.id));
  assert.match(g.logs.at(-1), /^Done\. Download job-tracker-mail/);
});

test("if the export's file goes missing mid-export, the next run says how to start again", async () => {
  const g = account(many(4));
  g.failGet = (id) => (id === "a3" ? "Backend Error" : null);
  assert.throws(() => g.run(), /Backend Error/);
  g.failGet = () => null;
  g.files.length = 0;
  assert.throws(() => g.run(), /run startOver, then exportJobMail/);
  g.run("startOver");
  g.run();
  assert.deepEqual(await g.ids(), ["a1", "a2", "a3", "a4"]);
});

test("slow downloads stop at the time limit", async () => {
  const g = account(many(40));
  g.perGet = 10_000;
  g.run();
  assert.equal(g.gets.length, 27);
  assert.match(g.logs.at(-1), /13 still to go/);
});

test("a big export is still one file, named for the days it covers", async () => {
  const body = "x".repeat(6_000_000);
  const g = account([1, 2, 3, 4].map((n) => mail(n, { body, when: day(2026, 9, n * 7) })));
  g.run();
  assert.deepEqual(g.files.map((f) => f.name), ["job-tracker-mail-26-9-7-to-26-9-28.json"]);
  assert.deepEqual(await g.ids(), ["a1", "a2", "a3", "a4"]);
});

test("a rate limit is waited out", async () => {
  const g = account(many(3));
  let refusals = 2;
  g.failGet = (id) => (id === "a2" && refusals-- > 0 ? "User-rate limit exceeded." : null);
  g.run();
  assert.deepEqual(g.slept, [15_000, 30_000]);
  assert.deepEqual(await g.ids(), ["a1", "a2", "a3"]);
});

test("a deleted message is skipped", async () => {
  const g = account(many(3));
  g.failGet = (id) => (id === "a2" ? "Requested entity was not found." : null);
  g.run();
  assert.deepEqual(await g.ids(), ["a1", "a3"]);
  assert.deepEqual(g.slept, []);
});

test("a run that fails keeps what it saved, and the next one carries on", async () => {
  const g = account(many(4));
  g.failGet = (id) => (id === "a3" ? "Backend Error" : null);
  assert.throws(() => g.run(), /Backend Error/);
  assert.deepEqual(await g.ids(), ["a1", "a2"]);
  g.failGet = () => null;
  g.run();
  assert.equal(g.files.length, 1);
  assert.deepEqual(await g.ids(), ["a1", "a2", "a3", "a4"]);
});

test("mail that never reached Drive is exported again", async () => {
  const g = account(many(2));
  g.failCreate = () => "Drive is full";
  assert.throws(() => g.run(), /Drive is full/);
  g.failCreate = () => null;
  g.run();
  assert.deepEqual(await g.ids(), ["a1", "a2"]);
});

test("import takes the page's backups too, and names a file it can't read", async () => {
  const store = memoryStore();
  const backup = { name: "backup.json", text: async () => JSON.stringify({ kind: "engjobkit-jobs", messages: [{ id: "b1" }] }) };
  const cut = { name: "cut-off.json", text: async () => '{"kind": "engjobkit-gmail-export", "messages": [' };
  await assert.rejects(importFiles([backup, cut], { py, store }), /cut-off\.json isn't a complete JSON file/);
  assert.deepEqual([...store.messages.keys()], ["b1"]);
});

test("the script asks to read mail and to touch only the Drive files it creates", async () => {
  const manifest = JSON.parse(await readJobsText("apps-script/appsscript.json"));
  assert.deepEqual(manifest.oauthScopes, ["https://www.googleapis.com/auth/gmail.readonly",
    "https://www.googleapis.com/auth/drive.file"]);
  // every Google service the script names is switched on
  assert.deepEqual(manifest.dependencies.enabledAdvancedServices.map((s) => s.userSymbol), ["Gmail", "Drive"]);
  assert.doesNotMatch(code, /GmailApp|DriveApp|MailApp|UrlFetchApp/);
});
