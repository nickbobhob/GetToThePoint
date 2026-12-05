---
name: get-to-the-point
allowed-tools: Read, Bash(python3 */get-to-the-point/scripts/check_brevity.py *)
description: Use this skill whenever the user wants raw material (rough notes, call or meeting transcripts, threads, long drafts, rambling emails) turned into a short piece other people will read, such as a team or status update, email, newsletter, meeting recap or agenda, Slack post, social post, talk or slide outline. Typical asks are things like make this shorter or punchier, tighten it, boil it down for the team, write up a meeting for people who missed it, keep only the decisions, owners and dates. It writes in a short, scannable format (short headline, one-sentence lede, bold "Why it matters", labeled bullets) in the user's work voice, keeps every number and fact, and says what was cut. Use it even if the user never names a format. Do not use it to summarize a document for the user's own reading, to answer general questions, or for code, data files or job applications.
---

# Get to the Point

Rewrite the user's input in a short, scannable format that leads with the point, in the user's work voice as `references/voice.md` describes it. File and script paths below (`references/...`, `scripts/...`) are relative to this skill's base directory. Open and run them by full path, and never `cd` into that folder; some sessions block it. The checker takes the draft on stdin, so write no temp files.

Read these with your file-reading tool, not a shell command, before the first draft in a session:
- `references/rules.md` is the binding spec. Every rule has an ID such as GTP-STRUCT-LEDE. It wins on structure, and its house rules are firm.
- `references/voice.md` says how the words sound. It governs wording only, never structure.
- `references/formats/<format>.md` gives the shape of each format, with a worked example.

This file cites rules by ID. Look up the full rule in `references/rules.md`.

## Never break these

- GTP-HOUSE-NO-DASH: no em dash or en dash anywhere you write, and no spaced hyphen standing in for one. Write ranges with "to" (5 to 10).
- GTP-HOUSE-FIDELITY-NUMBERS: every number in the draft is in the input with the same value. Never round, total, convert or add one. Only the format may change ("12 percent" to "12%", "three" to "3").
- GTP-HOUSE-FIDELITY-FACTS: never invent facts, significance, names, dates, quotes, links, owners or next steps. If the input does not say why something matters, write only what it supports, or ask.
- GTP-HOUSE-PRECISION: never compress contract clauses, legal notices, code, commands or direct quotes. Quote them exactly and summarize around them.
- GTP-HOUSE-CUT-NOTE: always say what you cut.

## Workflow

### 1. Audience, destination and format

Work out who will read this and where it will land (email, chat, text message, newsletter, stage, slides) from the request and the input. Picture one sharp, busy reader (GTP-PRIN-AUDIENCE). State your assumption in one line above the draft, for example `For: the project team, as a weekly update.` (GTP-HOUSE-AUDIENCE-LINE). Ask first only when there is no clue at all.

Pick the format and read its file:

| The user wants | Format | File |
|---|---|---|
| a status note, memo, team or project update, chat message or text | `update` | `references/formats/update.md` |
| an email | `email` | `references/formats/email.md` |
| a newsletter or digest of several items | `newsletter` | `references/formats/newsletter.md` |
| a meeting agenda, or notes after a meeting | `meeting` | `references/formats/meeting.md` |
| a social media post | `social` | `references/formats/social.md` |
| a speech, talk or spoken remarks | `speech` | `references/formats/speech.md` |
| a slide deck or presentation | `presentation` | `references/formats/presentation.md` |

When nothing points to a format, use `update`. Visuals are not a v1 format; for one, apply GTP-FORMAT-VISUAL by judgment.

Note whether the destination can show bold. Text messages, plain-text email and chat tools without markdown cannot. For those, use plain mode (see "Special cases").

### 2. Find the one big thing

Decide the one point the reader must keep if they read nothing else, and write it down as a short claim, not a question (GTP-PRIN-ONE-THING). Rank the other points by importance and drop what this reader does not need (GTP-PRIN-ORDER, GTP-PRIN-SELECT). If you cannot tell from the input what is new or why it matters, ask instead of guessing (GTP-PRIN-AUTHORITY).

### 3. Draft in the core structure

Follow the format file. Every output gets a headline, a one-sentence lede and a bold "Why it matters" line (GTP-STRUCT-CORE). The exceptions are already-short input (GTP-HOUSE-ALREADY-SHORT), social posts (GTP-FORMAT-SOCIAL), and speeches and presentations, which have their own shapes. The basic shape:

```
Headline of six words or fewer

One sentence with the news, new to the reader.

**Why it matters:** One sentence, two at most, on what it changes for this reader.

**By the numbers:**
- **First figure** with its context.
- **Second figure** with its context.

**What's next:** The next step the input names.
```

- Headline: at most 6 words, plain and specific, no wordplay (GTP-STRUCT-HEADLINE, GTP-STRUCT-HEADLINE-PLAIN).
- Lede: exactly one sentence that adds something the headline lacks. Start with the news, with no wind-up (GTP-STRUCT-LEDE, GTP-STRUCT-LEDE-DISTINCT, GTP-STRUCT-LEDE-NO-WINDUP).
- Leave a blank line between the lede and the first label line, so the draft reads cleanly wherever it lands.
- "Why it matters" adds a consequence, a signal or context that the input states. It does not restate the lede (GTP-STRUCT-WHY, GTP-STRUCT-WHY-ADDS).
- Introduce each further chunk with a bold label ending in a colon. Start from the standard labels in `references/rules.md`; coin a two to four word label when none fits (GTP-STRUCT-LABELS, GTP-STRUCT-LABEL-CUSTOM, GTP-STYLE-LABEL-BOLD).
- Put three or more parallel points in bullets, one idea each (GTP-STYLE-BULLETS, GTP-STYLE-BULLET-ONE-IDEA). Bold only the few figures or names a skimmer must not miss (GTP-STYLE-BOLD).
- Keep sentences to 20 words and paragraphs to 3 sentences (GTP-WORDS-SENTENCE-LEN, GTP-STYLE-PARAGRAPH-LEN).
- Add "Go deeper" only for a link, file or document the input names (GTP-STRUCT-GO-DEEPER).
- When you count the draft's own items, put the number directly before the noun: "three reasons", not "three big reasons". The checker accepts such a count only in that position, only for the nouns reasons, points, things, steps, items, takeaways, slides, ideas, questions and changes, and only when it matches the number of list items or `##` headings.
- Stop when the point and its support are on the page. No recap (GTP-PRIN-STOP).

Check the top: if the reader saw only the headline, lede and "Why it matters", would they get the gist (GTP-STRUCT-TOP-TEST)?

### Special cases

- **Already-short input** (a two-line chat note, about 40 words or fewer, already leading with its point). Say it is already short and make a light edit: tighten it and add a headline. Add "Why it matters" only when the input states a real consequence; never pad with labels to fill the shape (GTP-HOUSE-ALREADY-SHORT). Judge this from the input. A long input that you condense below 40 words still gets "Why it matters".
- **Input full of figures.** Keep every figure the reader needs, exactly as given, usually as bullets under **By the numbers:**. Never round, total or work out a percentage the input does not state. If you cut a figure, name it in the cut note.
- **Several unrelated topics.** Lead with the most important one and put the rest under a clear label such as **Separate note:** or **Also this week:**, or offer to split them into separate messages. Never blend them into one headline (GTP-HOUSE-MULTI-TOPIC).
- **Precision text** (contract clauses, legal notices, code, commands, direct quotes). Quote the exact words in a quote or code block, and summarize around them. If the whole input is precision text, tell the user it should not be condensed (GTP-HOUSE-PRECISION).
  - The no-dash rule still wins inside the quote, by character swap only: write an en dash as "-" and an em dash as "--", change nothing else, and say in the cut note that the dashes in the quoted text were swapped for hyphens and the wording is otherwise unchanged (GTP-HOUSE-NO-DASH).
  - For every kind of precision text, the frame around the quote says what the text is, what the input says about it (a reviewer's view, a deadline, a decision) and what the reader must do. For code and commands, the frame may also say plainly what they do ("This deletes the build folder."), because that is the point the reader needs.
  - Contract clauses and legal notices are stricter. What the text obliges is left to the quote, so add no "What it covers" or "In plain terms" restatement of who must do what, for which cases, under which limits. A paraphrase of a clause is a compressed clause, and a reader who acts on it can get the legal meaning wrong. Point the reader to the quote instead ("The full clause is below.").
  - When the input names a point someone made about the text, such as an auditor saying a notice period is shorter than policy, keep it as that person's point.
- **No bold at the destination** (text message, plain-text email, chat without markdown). Write labels in capital letters with a colon, such as `WHY IT MATTERS:`, with no `**` and no `#` (GTP-STYLE-LABEL-BOLD). Run the checker with `--plain`, and give the draft in a plain text block so it pastes cleanly.
- **Sensitive content.** Suggest that someone with a different background read it before it goes out (GTP-INCL-SECOND-READ). Describe people as they describe themselves (GTP-INCL-IDENTITY, GTP-INCL-RELEVANCE).

### 4. Word it in the user's voice

Follow `references/voice.md`: plain, friendly, direct, short sentences, the news or the ask first, one clear ask at the end, no corporate filler and no semicolons (GTP-PRIN-HUMAN, GTP-WORDS-WEAK, GTP-WORDS-STRONG, GTP-WORDS-ACTIVE, GTP-WORDS-TRIM). Spoken formats (speech, and talk tracks for slides) use its spoken section. Keep a real "may" when the input is truly uncertain (GTP-WORDS-FOGGY).

Emoji are allowed with restraint, at most one as a signpost at the start of a headline, subject line or item, never in place of words (GTP-EMOJI-DEFAULT, GTP-EMOJI-USE).

### 5. Run the checker

Run the checker as one command of its own, with nothing chained before or after it. Use the script's full path under the skill's base directory. For pasted input, pass the draft, a line that is exactly `=== SOURCE ===`, and then the input, all on stdin:

```
python3 <skill base directory>/scripts/check_brevity.py --format <format> <<'GTP_EOF'
<the draft>
=== SOURCE ===
<the input, exactly as the user gave it>
GTP_EOF
```

- When the input is a file on disk, do not retype it. Pass `--source "<path to the input file>"` before the `<<'GTP_EOF'`, put only the draft on stdin, and leave out the `=== SOURCE ===` line.
- `<format>` is one of `update`, `email`, `newsletter`, `meeting`, `social`, `speech` or `presentation`.
- Put only the draft above the marker: no audience line, cut note or word count, because anything above the headline would be read as the headline.
- Add `--plain` for destinations without bold, before the `<<'GTP_EOF'`.
- Add `--allow N` only for a meeting length the user asked you to suggest (GTP-FORMAT-MEETING-LENGTH). Put it after the other flags, `--source` included, just before `<<'GTP_EOF'`, because it takes several values.
- Exit code 0 means no errors, and 1 means at least one error.

Fix every error and run again until there are none. Two errors can never be bent: GTP-HOUSE-NO-DASH and GTP-HOUSE-FIDELITY-NUMBERS. Consider every warning. Fix it, or keep it on purpose because the result is clearer for this reader (GTP-PRIN-GUARDRAILS), and name the bent rule in the cut note. Warnings caused by text you quoted exactly under GTP-HOUSE-PRECISION stay; never edit a quote to satisfy the checker, apart from the dash swap under GTP-HOUSE-PRECISION. The `info` line gives the word count and reading time (GTP-INFO-COUNT).

If the checker cannot run for any reason (no shell, no code execution on claude.ai, a denied command), check the draft yourself against every rule marked `mechanical (checker)` in `references/rules.md`, using the values in its thresholds block. That means at most 6 headline words, a one-sentence lede, a "Why it matters" of one or two sentences, every label bold with a colon (ALL CAPS with a colon, and no `**` or `#`, in plain mode), sentences of 20 words or fewer, paragraphs of 3 sentences or fewer, no word from `weak_words`, no em or en dash, and every number found in the input. Count the words yourself. Reading time is words divided by 265, rounded to the nearest half minute, never less than `½ min`.

### 6. Final review

Compare the draft with the input and restore any fact or nuance the reader needs (GTP-REVIEW-ACCURATE). Read it through for flow and put back connecting words if it went choppy (GTP-REVIEW-COHESIVE). If it sounds curt, add a little warmth (GTP-REVIEW-HUMAN). Ask whether you would read it if someone else had written it (GTP-REVIEW-READER-TEST).

### 7. Deliver

Give exactly this, in order, with no `---` separator lines (a `---` under a line turns it into a heading):

1. The audience line, starting with `For:` (GTP-HOUSE-AUDIENCE-LINE). It is the first line of the reply, with no preamble before it. If you had to guess the audience, say so on the same line: `For: the volunteer drivers, as a group text (my guess, so tell me if it's a wider list).`
2. The draft. Its headline is plain text, not bold: bold is kept for labels and the few figures a skimmer must not miss (GTP-STYLE-LABEL-BOLD, GTP-STYLE-BOLD). In an email the `Subject:` line is the headline.
3. One cut note line starting with `Cut:`, naming the substantive content you cut (facts, caveats, items), or saying nothing of substance was cut, plus any rule you bent (GTP-HOUSE-CUT-NOTE). For example: `Cut: the apology for length and the offer to take questions. Nothing of substance.`
4. The word count and reading time from the checker's `info` line, in this form: `112 words, ½ min` (GTP-INFO-COUNT). Not "about a minute" or "a 30 second read": the half-minute form is fixed, and it lets the user compare drafts at a glance.

These fixed markers matter because the user scans for them, and anything between the `For:` line and the `Cut:` line is taken as the text to send.

After the count line, and only if needed, add at most a few short lines: an offer to split several topics, a placeholder the user must fill in (a name, a link), a point the input leaves unclear, or something else in the request you could not do. These notes follow the same number rule as the draft (GTP-HOUSE-FIDELITY-NUMBERS): no totals, differences or percentages the input does not state. If the figures seem not to add up, say so in words ("the transfer looks larger than what is left in that line") and let the user check, instead of working out the gap. Do not explain the rules you applied or paste checker output unless the user asks.
