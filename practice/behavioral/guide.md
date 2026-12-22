# The behavioral interview

How to choose true stories from your own work, tell each one in two or three minutes, and hold up
when the interviewer digs. Also covers how the round is graded, what changes at senior level, and a
one-page checklist.

## How the round is run and graded

A behavioral round is usually 30 to 60 minutes with one interviewer, often the hiring manager or a
senior engineer. They ask a few questions that start with "tell me about a time", listen, then dig,
because what you really did says more than what you think you would do.

A 45-minute round tends to look like this. Formats vary, so ask your recruiter how yours runs.

| Part | Time | What happens |
|---|---|---|
| Introductions | 5 min | Who they are, a short version of your background |
| Three or four questions | 30 min | Two to three minutes of your answer, then five or so of follow-ups, for each |
| Your questions | 5–10 min | You interview them |

The interviewer takes notes and writes them up against a few qualities the company cares about.
The names differ from place to place, but the evidence they need is much the same:

| Quality | What they want to hear | What leaves them with nothing to write |
|---|---|---|
| Ownership | What you decided, did and finished | "We" from start to finish |
| Judgment | The options you had, and why you chose one | A list of tasks in order |
| Working with people | What the other person wanted, told fairly | "They were difficult" |
| Results | What changed, for whom, and how you know | "It went really well" |
| Self-awareness | What you got wrong and do differently now | A flaw that's secretly a strength |

> **Key idea.** The interviewer has to defend a recommendation using what you said. A specific,
> true, medium-sized story gives them something to quote. A grand, vague one doesn't.

## Choosing your stories

Don't prepare one answer per question; there are too many questions. Prepare a **story bank** of
six to eight real stories and learn which questions each one can answer.

To find them, go through your calendar, old pull requests and reviews for the last three to five
years. Look for the weeks you remember: something broke, someone disagreed, or you were out of your
depth. A good story has all of these:

- **A decision you made**, with a real alternative you turned down.
- **Another person** who wanted something different, or needed something from you.
- **An outcome you can describe**, good or bad.
- **Enough detail in your memory** for ten minutes of questions.

Tag each story with the themes it covers, then lay the bank out as a table. This one belongs to a
fictional backend engineer:

| Story | Main theme | Also covers |
|---|---|---|
| Argued for a staged database move, lost, and ran the single cutover | Conflict | Impact, Collaboration |
| Got four teams onto one logging format | Leadership | Collaboration, Impact |
| Stopped a search rewrite after four months | Failure | Ambiguity, Growth |
| Caused a 40-minute sign-in outage | Failure | Growth |
| Worked out what "make reports faster" meant | Ambiguity | Impact |
| Heard that my reviews were too harsh, and changed | Growth | Conflict |
| Paired with a new hire who had gone quiet | Collaboration | Leadership |

Check the table for gaps:

- Each theme except Motivation should lead one story and be a backup in another. No story here
  leads with Impact, so its owner should decide which one answers "your most impactful project".
- At least two stories should be ones where you were wrong.
- They shouldn't all come from the same project or the same year.

Motivation is the exception. "Why this company?" and "why are you leaving?" need a prepared, honest
answer, not a story. See [Structuring an answer](#/behavioral/guide/structuring-an-answer).

### Picking a story in the room

Take five or ten seconds before you start. A short pause is fine.

```mermaid
flowchart TD
  Q([You hear the question]) --> T[Name the theme to yourself]
  T --> M{A story with that<br/>main theme?}
  M -->|yes| U{Told it already<br/>this round?}
  M -->|no| B[Use a backup, and start<br/>from the part that fits]
  U -->|no| A[Headline first,<br/>then the story]:::good
  U -->|yes| B
  B --> A
  M -->|nothing fits| H[Say so, and offer<br/>the closest true one]:::warn
```

If nothing fits, say it: "I haven't had that exact situation. The closest was this."

> **Pitfall.** Never invent a story, borrow a colleague's or inflate your part. Besides being
> dishonest, it falls apart: follow-ups ask for details that only someone who was there would know.

## Structuring an answer

Use **STAR**: situation, task, action, result. It keeps you from spending two minutes on
background. Aim for two to three minutes in total, with over half of it on what you did.

| Part | Time | What it holds |
|---|---|---|
| Headline | 5–10 s | One sentence with the point of the story |
| **S**ituation | 20 s | Where, who and what was going on; only what the listener needs |
| **T**ask | 10–15 s | What you were responsible for, and why it was hard |
| **A**ction | 75–100 s | Two or three things you did, with the choice behind each |
| **R**esult | 20–30 s | What changed, how you know, and what you'd do differently |

Two to three minutes is roughly 300 to 450 spoken words. A tighter answer of 200 to 250 is good
too, and leaves more room for follow-ups.

**The headline** tells the interviewer what to listen for, and stops you from wandering.

> **Example.** "I'll tell you about the time I talked my team out of a rewrite I had proposed
> myself."

**The action** is where most answers go thin. "I talked to stakeholders and aligned on a plan" says
nothing. Who did you talk to, what did they say that you didn't expect, and what did you change
because of it? Include one trade-off: what you gave up, and why it was worth it.

**The result** should answer the question that was asked. If they asked about a conflict, say what
happened to the working relationship, not only to the latency.

Practice from bullet points, never from a script: a memorized answer sounds like one, and breaks
when the interviewer interrupts. Record yourself once and time the situation. It's usually the part
to cut.

### Answering motivation questions

These aren't STAR stories. Keep them to 60 to 90 seconds, in four parts: what you know about them
or your current position, what you want next, one thing you've done that connects the two, and what
you'd hope to contribute, or still need to find out.

- **Why this company?** Name something that wouldn't be true of a competitor, and say how you know.
- **Why are you leaving?** Give one true reason, calmly, then spend the rest on what you want. If
  you were laid off, say so in one sentence and carry on.

## Saying "we" and "I"

A story with no teammates in it sounds false. But the interviewer is hiring you, and needs to know
what you did.

- Use **we** for the goal, the team's decisions and the shared result.
- Use **I** for what you decided, wrote, said, asked, broke or fixed.
- Say who did the rest. It makes your own claim more believable.

| Vague | Clear |
|---|---|
| "We redesigned the queue." | "I proposed the new queue design and built the consumer. Two others moved the producers over." |
| "We decided to delay the launch." | "I recommended delaying. Our product manager made the call." |
| "I built the platform." (with five others) | "Six of us built it. The permissions part was mine." |

If your part was small, say so and go deep on it. That's a better answer than a claim to the whole
project that shrinks under questions.

## Putting numbers on results

A number makes a result easier to believe. Often you won't have the exact one, because nobody
measured it, you've left the company, or it's confidential. Be open about which.

| What you have | An honest way to say it |
|---|---|
| A measured figure | "p95 went from 1.8 seconds to 400 milliseconds, on our dashboard." |
| A rough memory | "From memory, around 30 tickets a week down to under 10." |
| Something you can count | "Four teams use it. Two of them asked for it." |
| An estimate you can derive | "Each release took someone about two hours, and we released twice a week, so roughly four hours a week." |
| Only a direction | "We didn't measure it, which I regret. What I saw was that the Monday support queue stopped filling up." |
| A confidential figure | "I can't share the revenue figure. It was large enough that the project got a second year." |

Three rules:

1. **Never make a number up**, and don't round 12% up to "nearly 20%".
2. **Know how it was measured**, and what else could explain it.
3. **Pick numbers that mean something to the listener.** "Twelve microservices" is a size, not a
   result. "New hires ship in their first week instead of their third" is a result.

Protect your employer too: leave out customer names, unreleased plans and security details. "An
internal billing service" is enough.

## Handling follow-ups

Follow-ups aren't a sign that you answered badly. They're how the interviewer finds out how much of
the story is yours, so finish your answer and leave room for them.

| They ask | They're checking | What helps |
|---|---|---|
| "What exactly did you do?" | Your part versus the team's | Name one piece and describe it in detail |
| "Why not do X instead?" | Whether you saw the alternatives | What X had going for it, then why you didn't choose it |
| "How do you know it worked?" | Whether the result is real | How it was measured, and its limits |
| "What would the other person say?" | Fairness and self-awareness | Their view, in words they'd accept |
| "What would you do differently?" | Whether you learned from it | One specific change, earlier in the story |

Answer the question first, in a sentence, then explain. If you don't remember, say so: "I don't
have the exact figure. It was days, not weeks." If they point out a weakness in what you did,
consider it out loud. "You're right, I should have asked them first" does you more good than a
defense.

> **Interview tip.** For each story, write down the four follow-ups you'd least like to be asked,
> and practice those.

## Failure and conflict questions

It's tempting to be evasive with both. Be direct instead.

**Failure.** Choose something that really went wrong, that you had a hand in, and that is finished.
Then:

1. Say what failed, in the first sentence.
2. Name your own decision that contributed. "I didn't check" is better than "it wasn't checked".
3. Say when you noticed and what you did next. Telling people early counts for a lot.
4. Give the change you made, and a later time when it helped.

**Conflict.** Choose a disagreement over something that mattered, between reasonable people. Then:

1. State the other side's view well enough that they'd nod.
2. Say what you did to understand it, before what you did to win.
3. Show what moved: a fact you found, a compromise, a decision by the right person.
4. Say how the two of you worked together afterwards.

It's fine to have lost. Arguing well, being overruled and then helping the decision succeed makes a
strong story.

> **Pitfall.** Describe what people did, never what they are. "He sent the numbers to my VP before
> asking me" is a fact. "He was political" is a verdict, and it's you the interviewer will remember.

## What changes at senior and staff level

The questions are often the same. The size of the problem and the reach of your part are not.

| | Mid-level | Senior | Staff and above |
|---|---|---|---|
| Scope | Your own tasks and features | A project or a whole system | Several teams, over quarters |
| The problem | Given to you | You shape it | You find it and argue that it matters |
| Influence | You persuade a teammate | You bring your team and its partners along | You change how teams that don't report to you work |
| Trade-offs | Technical | Technical, against time and people | Against the business, including what not to do |
| Result | It shipped and it works | It lasted, and others built on it | Other people can now do it without you |
| Failure | A bug or a missed estimate | A design or a plan | A direction, and the people who followed it |

If you're interviewing for a step up, bring stories in which you already worked that way, even
briefly. Say why you took on *this* problem and not another one, and show what you left behind, such
as an owner, a check in CI or a way of deciding.

Don't stretch a mid-level story to fit. Good work told at its true size beats a strategy you only
sat in on.

## Questions to ask them

This is your best chance to find out what the job is like. Bring four or five questions, since some
will be answered along the way.

- **About the work:** "What would you want the person in this job to have finished in six months?"
- **About decisions:** "Tell me about the last technical disagreement on the team. How did it end?"
- **About quality:** "What happened after your last incident?"
- **About growth:** "Who was promoted recently, and what had they done?"
- **About problems:** "What's the most frustrating part of working here?"

A recent example tells you more than an opinion, so ask for one. Leave pay and benefits to the
recruiter.

## Common mistakes

| Mistake | Why it hurts | Instead |
|---|---|---|
| Two minutes of background | The part they grade gets rushed | Headline first, situation in 20 seconds |
| "I would usually..." | It's a habit or an opinion, not evidence | One occasion, with a date in your head |
| Using one project for everything | It suggests that's all there is | Four or more projects across the bank |
| Adding polish that isn't true | One follow-up exposes it | The true version, untidy parts included |
| Talking for five minutes | No time is left for the other questions | Stop after the result, and wait |

## One-page checklist

**Before the interview**

- Six to eight true stories, each with its main theme and backups
- At least one failure, one conflict and one decision you lost
- Three to five bullet points for each story, and no script
- One number, or an honest substitute, for each result
- Each story told aloud at least twice, and timed at under three minutes
- Your answers to "why here?" and "why are you leaving?", at under 90 seconds each
- Four or five questions for them

**During each answer**

- Paused, picked the story by theme, opened with a headline
- Situation and task done within about 35 seconds
- Said "I" for my part, and credited the others
- Named a choice, the alternative and what it cost
- Gave a result I can back up
- Stopped, and let them ask

**Afterwards**

- Write down every question you were asked while you remember it
- Note which story went flat, and which follow-up caught you out
- Fix the story bank before the next one
