// Reads stories out of a markdown file for the story bank (behavioral.js), above all the
// behavioral-stories.md the career-record skill writes: one "## theme: title" heading per story,
// then bold labels ("**Situation.**", "**What I did.**", ...). No DOM, so Node can test it.

const LABELS = [
  ["situation", /^(situation|context|background)\b/i],
  ["task", /^(task|goal|the goal)\b/i],
  ["action", /^(action|actions|what i did)\b/i],
  ["result", /^(result|results|outcome|what happened)\b/i],
  ["learned", /^(what i learned|learning|lesson|lessons)\b/i],
];
// What a heading says when it's about each theme.
const THEME_WORDS = {
  Conflict: /disagree|conflict|pushback|pushed back|difficult/i,
  Leadership: /lead|led\b|authority|mentor|influence/i,
  Failure: /fail|mistake|outage|wrong|broke/i,
  Ambiguity: /ambigu|unclear|undefined|vague|nobody could/i,
  Impact: /impact|proud|win\b|achieve|deadline/i,
  Growth: /growth|grew|learn|feedback/i,
  Collaboration: /collab|cross-team|teammate|partner|onboard/i,
  Motivation: /motivat|why /i,
};

// [{title, themes, situation, task, action, result}], for the headings that have some text.
export function storiesFromMarkdown(text, themes) {
  const out = [];
  for (const block of text.replace(/\r\n/g, "\n").split(/^##\s+/m).slice(1)) {
    const [heading, ...lines] = block.split("\n");
    const story = { situation: "", task: "", action: "", result: "", learned: "" };
    let part = "situation"; // text before the first label
    for (const line of lines) {
      const label = line.match(/^\s*(?:[-*]\s+)?(?:\*\*|###\s+)([^*:.]+)[.:]?(?:\*\*)?[.:]?\s*(.*)$/);
      const found = label && LABELS.find(([, pattern]) => pattern.test(label[1].trim()));
      if (found) part = found[0];
      story[part] += `${found ? label[2] : line}\n`;
    }
    const { learned, ...parts } = Object.fromEntries(Object.entries(story).map(([k, v]) => [k, v.trim()]));
    if (learned) parts.result = [parts.result, `What I learned: ${learned}`].filter(Boolean).join("\n\n");
    if (!Object.values(parts).some(Boolean)) continue;
    // "A failure: locking the orders table" names the kind of story, then the story.
    const [, kind, rest] = heading.match(/^([^:]{3,60}):\s+(.+)$/) ?? [null, "", heading];
    const title = rest.trim();
    out.push({
      title: title.charAt(0).toUpperCase() + title.slice(1),
      themes: themes.filter((t) => kind.toLowerCase().includes(t.toLowerCase()) || THEME_WORDS[t]?.test(kind || heading)),
      ...parts,
    });
  }
  return out;
}
