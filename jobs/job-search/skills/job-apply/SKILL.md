---
name: job-apply
description: Fill out job applications and draft written answers. A run asks for the user's reference folder, profile file (creating it from their answers if there is none) and job links. For each link it reads the posting, checks the location, fills the application in Chrome (contact details, work authorization, EEO/self-ID, resume upload), drafts written answers and cover letters in the user's voice from their reference docs, finds people to contact, logs it in a tracker, and stops before submitting. Use whenever the user pastes job links (Greenhouse, Lever, Ashby, Workday, iCIMS, LinkedIn, company careers pages), says things like "apply to this" or "fill this out", pastes application questions or wants draft answers or a cover letter, or asks about their application tracker or marks an application submitted, rejected or interviewing.
---

# Job apply

Turns a job link into an application that's filled in and waiting for the user's review, plus a folder holding the posting, drafted answers and people to contact. Everything about the user (identity, location rules, target roles, work authorization, EEO answers, resume) comes from their profile and reference folder. Nothing about them is written into this skill.

The user reviews and submits. Everything entered on a form is something the user is telling an employer, so accuracy matters more than completeness: when the profile or resume doesn't answer a question, leave it blank and put it on the "needs you" list rather than guessing.

## Where things live

The **job-search folder** holds what this skill writes: `$JOB_SEARCH_DIR` if set, otherwise the current directory if it has `job-paths.json`, `profile.schema.json` or `reference/profile.yaml`, otherwise `~/job-search`.

| What | Path |
|---|---|
| Where the user's reference folder and profile are | `job-paths.json` in the job-search folder |
| Profile (personal data, EEO answers, location rules, target roles, resume path, reference docs) | the file the user names (default `reference/profile.yaml`) |
| Resume, career record, stories and project write-ups | the reference folder the user names (default `reference/`) |
| One folder per application | `applications/<YYYY-MM-DD>-<company>-<role>/` (lowercase, hyphens, under ~60 characters) |
| Tracker (CSV, opens in Excel) | `tracker.csv` (see The tracker, below) |
| Questions to ask when there's no profile | this skill's `references/profile-questions.md` |
| How to draft written answers and cover letters | this skill's `references/written-answers.md` |
| Site-specific tips (Greenhouse, Lever, Ashby, Workday, LinkedIn, ...) | this skill's `references/ats-notes.md` |
| Finding people to contact | the `job-contacts` skill |
| What a profile looks like, with fake data | `examples/reference/profile.yaml` |

Write personal data only to the reference folder, the profile, `job-paths.json`, the application folders and the tracker.

## The tracker

`tracker.csv` in the job-search folder holds one row per application, under this header:

```
id,date_added,company,role,location,url,ats,status,date_updated,folder,notes
```

Edit the file directly, and carefully, since it's the user's record of what they've applied to:

- If it's missing, create it with that header. Keep it UTF-8, and leave other rows and the column order as they are.
- Quote any field that holds a comma, a quote or a line break, and double the quotes inside it.
- **Looking up a link:** the same job turns up under different links, so compare them with these differences ignored: `http` or `https`, `www.`, letter case, a trailing `/`, a trailing `/apply` or `/application`, and tracking parameters (`utm_*`, `gh_src`, `source`, `src`, `ref`, `referrer`, `lever-source`, `lever-origin`, `trk`, `trackingid`, `refid`). `boards.greenhouse.io` and `job-boards.greenhouse.io` are the same site. Check every row before adding one.
- **Adding a row:** only for a link that isn't there; otherwise update its row. `id` is one more than the highest `id`; `date_added` and `date_updated` are today (YYYY-MM-DD).
- **Updating a row:** change only the fields that changed, and set `date_updated`. Add a note to the end of `notes` as `YYYY-MM-DD: text`, separated from earlier ones by ` | `. Never drop earlier notes.
- Read the file back after writing, and check that the row count and the changed row are right. If it can't be written, it's probably open in Excel: ask the user to close it.

## Start of a run

Ask for these three in one message, leaving out any the user already gave, and wait for the answer before opening any link:

1. **Reference folder:** where their resume, career record, stories and project write-ups are.
2. **Profile file:** where `profile.yaml` (the answers that go on forms) is, or should be saved.
3. **Job links:** the postings to apply to.

Offer the paths saved in `job-paths.json` as defaults, so the user only has to confirm. The first time, suggest `reference/` and `reference/profile.yaml` in the job-search folder. Then save both as absolute paths with forward slashes:

```json
{"reference_folder": "C:/Users/me/job-search/reference", "profile": "C:/Users/me/job-search/reference/profile.yaml"}
```

- If the reference folder doesn't exist or there's no resume to be found, say so and ask for the right folder or file. The `career-record` skill can start a reference folder.
- **If the profile doesn't exist**, ask every question in `references/profile-questions.md` and write the file.

Tracker updates (at the end) need none of this.

## Setup check (once per session)

1. Read the profile. If anything this run needs still says `TODO` or still has the example's fake values (the name "Jordan Example", an `@example.com` email), ask the user for those fields before touching any form, and write the answers into the profile so they only answer once.
2. Read the resume at `resume.path`: absolute, or relative to the reference folder, then to the job-search folder. Make it absolute before passing it to a tool. Blank `background` fields in the profile come from it: current employer and title are the most recent role, plus education and years of experience. If the file is missing, ask where it is and save the path.
3. Check that you can use the user's own signed-in Chrome. If you can't, tell the user to connect their agent to Chrome, then stop. Work in new tabs, one per application, and leave the user's other tabs alone.

## For each job link

Work through links one at a time, since they share one browser.

### 1. Read the posting and check fit

- Check the tracker first: look the link up as The tracker describes. If it's already submitted or ready for review, tell the user and skip it unless they say otherwise.
- Open the link and read the page text. Pull out company, job title, team, location(s), workplace type (onsite / hybrid / remote), pay range if listed, and the full description.
- Location fit, against `location.acceptable_locations`: a posting is fine if any of its locations matches one of the user's options. If none do (say, hybrid in a city the user didn't list, or remote only in another country), don't fill anything: tell the user why, log it with status `skipped-location`, and move on. If it's unclear ("Multiple locations", "Remote – Americas"), continue and raise it in the summary.
- If the role is clearly below the level in `preferences.target_roles` (for example intern, new grad or junior when the user wants senior roles), mention it before filling.
- Create the application folder and write `job.md`: a header (company, title, location, workplace type, pay range, URL, date read) followed by the posting text. Postings vanish when roles close, and the answer drafts and later interview prep both need the text.

### 2. Get to the form

- Click Apply. Many company career pages hand off to an applicant tracking system; note which one (Greenhouse, Lever, Ashby, Workday, iCIMS, SmartRecruiters, LinkedIn Easy Apply, or other) and read its section in `references/ats-notes.md`.
- If the site wants the user to sign in or create an account (normal for Workday, iCIMS, Taleo), stop and ask the user to do that in the tab, then carry on. Passwords, verification codes and CAPTCHAs are for the user to enter.

### 3. Fill the form

Profile values that have a fixed set of answers are stored as keys (`not_a_protected_veteran`, `us_citizen`, `decline`), not as form wording; the keys are listed in `references/profile-questions.md`. Answer with the form option that means the same thing, since every employer words these differently: `true` / `false` become Yes / No; `decline` becomes the form's decline option ("Decline to self-identify", "I don't wish to answer", "Prefer not to say"); `eeo.other_self_id_questions: ask` means leave that question blank and list it. If no option on the form has the meaning, leave it blank and list it rather than picking the nearest-sounding one.

Go section by section. Find the section's form fields, set plain inputs, textareas, native selects and checkboxes directly, and click and type for custom dropdowns and button groups. Re-read each section afterwards to confirm the values stuck, because custom widgets often ignore values set programmatically.

| The form asks for | Answer with |
|---|---|
| Name, email, phone, LinkedIn, GitHub, website | `identity.*`; skip optional fields left blank in the profile. If the phone has a separate country-code dropdown, pick the code for `location.country`. |
| Location, city, address | `location.*`; for a single-line location field use "`<city>`, `<state>`" |
| Current employer / title, years of experience, education | `background.*`, or the resume where those are blank |
| Resume / CV | Upload `resume.path` (absolute) straight to the form's file input. Don't click the upload button: it opens a native file picker you can't operate. If the upload is rejected, ask the user to attach the file and name the exact button. |
| Cover letter | If optional, leave it empty unless the user asked for one. If required, draft it (step 4). |
| Authorized to work / need sponsorship now or later / citizenship | `work_authorization.*` |
| Security clearance | Holds one: `work_authorization.security_clearance`. Willing or able to obtain one: `work_authorization.willing_to_obtain_clearance`. |
| Languages | `identity.languages` |
| Willing to relocate? | `location.open_to_relocation`. If the office is in an area the user already lives in or listed in `acceptable_locations`, answer Yes / not applicable. |
| Able to work onsite or hybrid at an office in one of `acceptable_locations`? | Yes |
| Desired salary | `preferences.salary_expectation`. When it's `ask-per-job`, leave it blank, keep filling, and ask in the summary, quoting the posted pay range if there is one. Fill it in once they answer. |
| Start date / notice period | `preferences.earliest_start` |
| How did you hear about us? | The source the user mentioned, otherwise `preferences.heard_about_default` |
| Gender, pronouns, Hispanic/Latino, race, veteran status, disability | `eeo.*`, choosing the option closest in meaning (wording varies between forms, e.g. a combined "White (Not Hispanic or Latino)" option) |
| Sexual orientation, transgender identity, LGBTQIA+ | `eeo.sexual_orientation`, `eeo.transgender`, `eeo.lgbtqia` |
| Any other self-identification question | `eeo.other_self_id_questions` |
| Military spouse? Member of the National Guard or Reserves? | `military.military_spouse`, `military.national_guard_or_reserves` (true = Yes, false = No). If the profile lacks them, leave blank and list. These are different from `eeo.veteran_status`. |
| "May we contact you by SMS?" / "Allow AI or automated tools to review your application?" | `consents.sms_contact` and `consents.ai_application_review` (true = agree or opt in, false = decline or opt out). If the profile lacks a value, leave it for the user. |
| Yes/no or years-of-experience screening ("5+ years of Go?") | Answer only when the resume clearly supports it; otherwise leave blank and flag |
| Anything else the profile doesn't cover (worked here before? relatives at the company? non-compete?) | Leave blank and add to the needs-you list |
| Written questions | Step 4 |

Leave these for the user: checkboxes that accept terms, privacy policies or data-processing consent, marketing opt-ins (such as "contact me about future jobs"), cookie banners other than declining non-essential cookies, and any e-signature or "I certify this is true" attestation. The one exception is the two routine consents the user has answered in the profile (`consents.sms_contact` and `consents.ai_application_review`), which you answer as the profile says. Note each leave-for-user item in the summary.

If the site parses the resume into work-history fields (Workday, Lever, Ashby), check the parsed titles, employers and dates against the resume and fix errors.

### 4. Written questions

Collect each free-text question with its exact wording and any length limit, then draft the answers as `references/written-answers.md` says, writing `answers.md` in this application's folder. Paste the drafts into their fields and list them in the summary as drafts to read before submitting.

**Human-check questions.** Some forms add an instruction to a question to detect AI-written or auto-filled applications: start with a code word ("kiwi"), answer in all lowercase, include a phrase, and so on. Draft these too, following the instruction exactly, so the user has a starting point. But don't type them into the form. They are bot-detection checks, so leave the field empty, mark the draft "Enter yourself" in `answers.md`, and list it in the summary so the user can paste or retype it.

### 5. Stop before submitting

Don't click the final Submit / Send application button. Moving between steps of a multi-page form (Next, Save and Continue) is fine, because that saves progress without submitting.

Write `fill-log.md` in the folder: what was filled and from where, what was left blank and why, consent boxes left for the user, and which answers are drafts. If the form had human-check questions (step 4), put them in a section at the very top titled "Enter these yourself": for each, the exact question and its finished draft in a quoted block the user can copy from, plus any `[ADD]` placeholders still open. Leave the tab open on the form.

If the user later tells you to submit a specific application, click submit, check that a confirmation page appeared, and update the tracker to `submitted`.

### 6. People to contact

Use the `job-contacts` skill for the company and role; it writes `contacts.md`. When several links are at the same company, search once and reuse the list, adjusting the notes for each role.

### 7. Log it

Add the application's row to the tracker (or update the one it has): company, role, link, location, ATS, the folder's path, status `ready-for-review`, and a note of anything notable.

## Summary for the user

After the last link, give a short summary per job:

- **Company, Role** (location): tab ready for review, or skipped and why
- Needs you: blank fields, consent boxes, draft answers to read
- Contacts: the people found, with profile links (details in `contacts.md`)

End with the folder paths.

## Drafting answers without filling a form

When the user only wants answers or a cover letter (they pasted questions, or there's no form to fill), don't ask for job links. Ask for the reference folder, and the profile if they have one (a missing profile doesn't need the questions here), then follow `references/written-answers.md`.

## Tracker updates

When the user reports progress ("I submitted the Northwind one", "Contoso rejected me", "got a recruiter screen at Fabrikam"), find the row by company and update its status and notes. If more than one row fits, ask which. For "what have I applied to?" list the rows and how many have each status. Statuses: `ready-for-review`, `submitted`, `skipped-location`, `skipped`, `interviewing`, `rejected`, `offer`, `withdrawn`.
