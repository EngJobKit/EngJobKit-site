// Get your mail: the Apps Script that exports job mail from your own Google account (shown with
// your search written into it), the tracker's settings, and your data in this browser (export,
// import, delete).

import { buildScript, importFiles } from "./mail-import.js";
import { py } from "./python.js";
import { clearAll, countMessages, exportAll, getKV, setKV } from "./store.js";
import { bindCopy, copyBlock, esc, isoDay, mount, plural, toast, topnav } from "./ui.js";

export const defaultSince = () => { const d = new Date(); d.setMonth(d.getMonth() - 3); return isoDay(d); };
const listOf = (text) => String(text || "").split(/[\s,]+/).map((s) => s.trim().toLowerCase()).filter(Boolean);
// the settings that change what the script searches for
const searchOf = (s) => JSON.stringify([s.since, s.before, s.terms, s.everything]);

export async function loadSettings() {
  return { since: defaultSince(), before: "", terms: "", everything: false, vendorDomains: [], ignoreSenders: [],
    ...((await getKV("settings", {})) ?? {}) };
}

async function siteText(path) {
  const res = await fetch(new URL(path, import.meta.url));
  if (!res.ok) throw new Error(`Couldn't load ${path} (${res.status})`);
  return res.text();
}

// The two files to paste into the Apps Script editor.
async function scriptFiles(s) {
  const [manifest, code, query] = await Promise.all([
    siteText("apps-script/appsscript.json"),
    siteText("apps-script/Code.gs"),
    py("query", { since: s.since, before: s.before || null, terms: s.terms, everything: s.everything }),
  ]);
  return { manifest, code: buildScript(code, query) };
}

export async function renderGmail(rescan) {
  let s = await loadSettings();
  // keep the first day shown, so the script and the tracker don't drift forward from visit to visit
  if (!(await getKV("settings"))?.since) await setKV("settings", s);
  const [mail, apps] = [await countMessages(), (await getKV("apps", [])) ?? []];
  const link = (href, text) => `<a href="${href}" target="_blank" rel="noopener">${text}</a>`;
  const preparing = '<p class="dim small">Preparing the file…</p>';
  const root = mount(`${topnav("gmail")}<main class="page jobs">
    <div class="privacy-banner" role="note">
      <svg viewBox="0 0 24 24" aria-hidden="true"><rect x="5" y="11" width="14" height="10" rx="2"/><path d="M8 11V7a4 4 0 0 1 8 0v4"/></svg>
      <div><strong>Your mail stays yours.</strong> Your own script saves it to your own Drive, and this page reads
        that file in your browser without uploading it.</div>
    </div>

    <h1>Get your mail</h1>
    <p class="lead">One-time setup, about 5 minutes: a short script in your own Google account saves your job emails
      as a file you import here. No Google Cloud project needed.</p>

    <section class="panel">
      <h2>1. What to export</h2>
      <div class="settings-grid">
        <label class="field"><span>Since</span><input type="date" id="since" value="${esc(s.since)}"></label>
        <label class="field"><span>Before (optional)</span><input type="date" id="before" value="${esc(s.before)}"></label>
        <label class="field wide"><span>Search words (optional, Gmail syntax)</span>
          <input type="text" id="terms" placeholder="Default: application, interview, offer, …" value="${esc(s.terms)}"></label>
        <label class="check wide"><input type="checkbox" id="everything" ${s.everything ? "checked" : ""}>
          All mail in the range, not just job mail (slower)</label>
        <label class="field"><span>Assessment services (optional)</span>
          <textarea id="vendors" rows="3" placeholder="assessments.example.com">${esc(s.vendorDomains.join("\n"))}</textarea>
          <small class="dim">Domains that email for employers, one per line.</small></label>
        <label class="field"><span>Ignore senders (optional)</span>
          <textarea id="ignore" rows="3" placeholder="newsletters.example.com&#10;someone@example.org">${esc(s.ignoreSenders.join("\n"))}</textarea>
          <small class="dim">Domains or addresses, one per line.</small></label>
      </div>
      <div class="actions"><button class="primary" data-save-settings>Save settings</button></div>
    </section>

    <section class="panel">
      <h2>2. Create the script</h2>
      <ol class="setup-steps">
        <li>Open ${link("https://script.google.com/home", "Google Apps Script")} &gt; <strong>New project</strong>.</li>
        <li><strong>Project Settings</strong> (the gear) &gt; tick
          <strong>Show "appsscript.json" manifest file in editor</strong>.</li>
        <li>Back in the <strong>Editor</strong>, open <strong>appsscript.json</strong> and replace everything in it
          with this. It limits the script to reading mail and to the Drive files it creates.
          <div data-script="manifest">${preparing}</div></li>
        <li>Open <strong>Code.gs</strong> and replace everything in it with this, which holds your search from step 1.
          <div data-script="code">${preparing}</div></li>
        <li><strong>Save</strong> (Ctrl+S).</li>
      </ol>
    </section>

    <section class="panel">
      <h2>3. Run it</h2>
      <ol class="setup-steps">
        <li>With <strong>exportJobMail</strong> selected in the toolbar, choose <strong>Run</strong>.</li>
        <li><strong>Review permissions</strong> &gt; pick your account. If Google says it hasn't verified the app (it's
          your own script), choose <strong>Advanced</strong>, then go to your project.</li>
        <li>Allow both: reading your email, and the Drive files this script creates.</li>
        <li>Watch the <strong>Execution log</strong>. A run saves a few hundred emails at most: if it says some are
          still to go, run it again.</li>
      </ol>
    </section>

    <section class="panel">
      <h2>4. Import</h2>
      <ol class="setup-steps">
        <li>In ${link("https://drive.google.com/drive/search?q=job-tracker-mail", "Google Drive")}, download the
          <strong>job-tracker-mail</strong> files.</li>
        <li>On the <a href="#/">Tracker</a>, choose <strong>Import mail</strong> and pick them all.</li>
      </ol>
      <p class="dim small">To update later, run the script again and import the new files: it saves only new mail. The
        files hold your full emails, so delete them from Drive and your computer once imported. If you lose one before
        importing it, run <strong>startOver</strong>, then <strong>exportJobMail</strong>.
        ${link("https://myaccount.google.com/connections", "Remove the script's access any time")}.</p>
    </section>

    <section class="panel">
      <h2>Your data</h2>
      <p>${plural(mail, "email")} and ${plural(apps.length, "application")} in this browser.</p>
      <div class="actions">
        <button data-export>Export</button>
        <label class="button-like">Import<input type="file" id="import" accept=".json,application/json" multiple hidden></label>
        <button class="danger" data-delete>Delete everything</button>
        <span id="import-state" class="dim small" role="status"></span>
      </div>
      <p class="dim small">Exports include your full emails: keep them private.</p>
    </section>
  </main>`);
  bindCopy(root);
  const $ = (sel) => root.querySelector(sel);

  let latest = 0;
  async function showScript() {
    const mine = ++latest;
    const show = (name, html) => { $(`[data-script="${name}"]`).innerHTML = html; };
    show("manifest", preparing);
    show("code", preparing);
    try {
      const files = await scriptFiles(s);
      if (mine !== latest) return; // the settings changed while this one was being made
      show("manifest", copyBlock(files.manifest));
      show("code", copyBlock(files.code));
    } catch (err) {
      const failed = `<p class="callout info">Couldn't prepare the file: ${esc(err.message)} Reload to try again.</p>`;
      show("manifest", failed);
      show("code", failed);
    }
  }
  showScript(); // not awaited: Python takes a few seconds to start, and the rest of the page needn't wait

  $("[data-save-settings]").onclick = async () => {
    const since = $("#since").value;
    const before = $("#before").value;
    if (!since) return toast("Pick the first day to export mail from.", "bad");
    if (before && before <= since) return toast("The end date has to be after the start date.", "bad");
    const old = searchOf(s);
    s = { ...(await loadSettings()), since, before, terms: $("#terms").value.trim(),
      everything: $("#everything").checked, vendorDomains: listOf($("#vendors").value), ignoreSenders: listOf($("#ignore").value) };
    await setKV("settings", s);
    const changed = searchOf(s) !== old;
    if (changed) showScript();
    try {
      if (mail) await rescan();
      toast(changed ? "Saved. If you already made the script, paste Code.gs again." : "Settings saved.", "good");
    } catch (err) {
      toast(`Saved, but sorting the mail failed: ${err.message}`, "bad");
    }
  };

  $("[data-export]").onclick = async () => {
    const data = await exportAll();
    const blob = new Blob([JSON.stringify(data)], { type: "application/json" });
    const a = document.createElement("a");
    a.href = URL.createObjectURL(blob);
    a.download = `job-tracker-${isoDay(new Date())}.json`;
    a.click();
    setTimeout(() => URL.revokeObjectURL(a.href), 10_000);
  };

  $("#import").onchange = async (e) => {
    const files = [...e.target.files];
    e.target.value = "";
    if (!files.length) return;
    const status = $("#import-state");
    status.textContent = "Importing…";
    try {
      const { added, unreadable } = await importFiles(files, {
        onProgress: (p) => { status.textContent = `Reading ${p.done} of ${plural(p.total, "email")}…`; },
      });
      status.textContent = "Sorting…";
      await rescan();
      toast(`Imported: ${plural(added, "new email")}.${unreadable ? ` ${unreadable} couldn't be read.` : ""}`, "good");
      if (root.isConnected) renderGmail(rescan); // not if you've moved to another page meanwhile
    } catch (err) {
      status.textContent = "";
      toast(err.message, "bad");
    }
  };

  $("[data-delete]").onclick = async () => {
    if (!confirm("Delete all your mail, applications, settings and postings from this browser?")) return;
    await clearAll();
    toast("Deleted.", "good");
    renderGmail(rescan);
  };
}
