---
name: application-profile
description: Create or complete the user's job application profile (profile.yaml), the answers that go on application forms, by asking about contact details, acceptable locations, work authorization, voluntary self-ID, target roles and resume. Use when the user runs /application-profile or asks to set up or update their application profile, and when the job-apply or career-record skill reaches its profile step.
---

# Application profile

The profile, `profile.yaml`, holds the answers that go on application forms. Its shape is `examples/reference/profile.yaml` (copy its layout, none of its values).

## Which file

Use the profile file the user or the calling skill named. If neither did, ask, suggesting `profile.yaml` in their reference folder.

- **No file there:** ask every question below and write it.
- **A file there:** keep its answers. Ask only for required fields, and anything the current task needs, that are missing, still say `TODO` or still have the example's fake values (the name "Jordan Example", an `@example.com` email). Write those answers into the file, so the user only answers once. Change other answers only when the user asks.

## How to ask

- One group per message, in order, so the user can answer a whole group at once. Show the choices for fixed-answer questions, accept plain words, and store the key.
- You may suggest answers found in the resume (name, email, phone, links, city) for the user to confirm. Never infer pronouns, self-ID, work authorization or consents from a name, a resume or anything else: ask.
- Save the file after each group, so a stopped run keeps what was answered.
- `*` is required: write `TODO` if the user can't answer yet. Other text questions left unanswered are `""` (lists are `[]`). Quote free text; yes/no answers are `true` / `false`.

## 1. About you

| Key (`identity.`) | Ask |
|---|---|
| `first_name` *, `last_name` * | Name |
| `preferred_name` | Preferred name, if not the first name |
| `pronouns` | `he/him`, `she/her`, `they/them`, `other`, or `""` to leave it off forms |
| `email` * | Email |
| `phone` * | Phone, without the country code |
| `linkedin_url`, `github_url`, `portfolio_url` | LinkedIn, GitHub, website (full `https://` URLs) |
| `languages` | Spoken languages, e.g. "English (fluent)" |

## 2. Location

| Key (`location.`) | Ask |
|---|---|
| `city` *, `state` *, `country` *, `zip` | Where they live |
| `street_address` | Only for forms that require it |
| `acceptable_locations` * | Where they'd work, one entry per area or arrangement ("Denver area, onsite or hybrid", "Remote within the US"). Jobs anywhere else are skipped. |
| `open_to_relocation` | Open to relocating? (`false` if unanswered) |

## 3. Work authorization

| Key | Ask |
|---|---|
| `work_authorization.citizenship` * | `us_citizen`, `us_permanent_resident`, `work_visa` (H-1B, L-1, TN, OPT), `other` |
| `work_authorization.authorized_to_work_in_us` * | Authorized to work in the US? |
| `work_authorization.requires_sponsorship_now` * | Need sponsorship now? |
| `work_authorization.requires_sponsorship_future` * | Need sponsorship later? |
| `work_authorization.security_clearance` | `none` (if unanswered), `public_trust`, `confidential`, `secret`, `top_secret`, `top_secret_sci` |
| `work_authorization.willing_to_obtain_clearance` * | Willing to get a clearance? |
| `military.military_spouse` | Military spouse? Leave the key out to be asked each time. |
| `military.national_guard_or_reserves` | National Guard or Reserves? Leave the key out to be asked each time. |
| `consents.sms_contact` | OK to be texted about applications? Leave the key out to be asked each time. |
| `consents.ai_application_review` | OK for AI tools to review applications? Leave the key out to be asked each time. |

## 4. Voluntary self-ID

Say these are all optional and `decline` is always fine. Offer "decline them all" as a one-word answer. Anything unanswered is `decline`.

| Key (`eeo.`) | Choices besides `decline` |
|---|---|
| `gender` | `man`, `woman`, `non_binary`, `other` |
| `pronouns` | `he/him`, `she/her`, `they/them`, `other` (use `identity.pronouns` if set) |
| `hispanic_or_latino` | `hispanic_or_latino`, `not_hispanic_or_latino` |
| `race` | `american_indian_or_alaska_native`, `asian`, `black_or_african_american`, `native_hawaiian_or_pacific_islander`, `white`, `two_or_more` |
| `veteran_status` | `not_a_protected_veteran`, `protected_veteran` |
| `disability_status` | `no_disability`, `has_disability` |
| `sexual_orientation` | `heterosexual`, `gay_or_lesbian`, `bisexual`, `pansexual`, `asexual`, `queer`, `other` |
| `transgender` | `transgender`, `not_transgender` |
| `lgbtqia` | `lgbtqia`, `not_lgbtqia` |
| `other_self_id_questions` | Any other self-ID question: `decline`, or `ask` (leave it blank and ask) |

## 5. Roles and resume

| Key | Ask |
|---|---|
| `preferences.target_roles` * | The level and kind of role, e.g. "Senior or staff backend engineer" |
| `preferences.salary_expectation` | A fixed figure, or `ask-per-job` (if unanswered) |
| `preferences.earliest_start` | Earliest start, e.g. "Two weeks after an offer" |
| `preferences.heard_about_default` | Usual answer to "How did you hear about us?" |
| `resume.path` * | The resume to upload (employers see its file name). Look in the reference folder and suggest it; store the file name if it's in that folder, otherwise the absolute path. |
| `resume.google_doc_url` | The resume as a Google Doc, if there is one |

## 6. Extras

| Key | Ask |
|---|---|
| `reference_docs` | Google Drive docs to draft answers from: each one's `url` and what it covers (`use_for`) |
| `contacts.shared_background` | Groups they're part of (clubs, meetups, bootcamps), used to find contacts |

Don't ask for these: set `contacts.count` to `3`, and leave `background.current_title`, `background.current_employer`, `background.years_of_experience` and `background.education` blank, since they come from the resume.
