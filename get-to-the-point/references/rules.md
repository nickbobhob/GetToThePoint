# Get to the Point rules

This file is the spec for the `get-to-the-point` skill: numbered rules for short, scannable writing that leads with the point, plus a set of firm house rules.

**How to read it:**
- Every rule has an ID, `GTP-<AREA>-<NAME>`. The checker, SKILL.md, the format references and the eval graders cite rules by ID.
- `GTP-FORMAT-<NAME>` is the main rule for one output format. `GTP-FORMAT-<NAME>-<PART>` rules add detail to it.
- **Check** says who enforces the rule. `mechanical (checker)` means `scripts/check_brevity.py` tests it, at the severity given (`error`, `warn` or `info`). `judgment (grader)` means the writer and the eval graders apply it by reading.
- Most rules are guardrails, not laws (see GTP-PRIN-GUARDRAILS). The house rules are the exception: they are firm.
- The output never uses em or en dashes (see GTP-HOUSE-NO-DASH).
- The skill runs in Claude Code and on claude.ai. Where the checker script cannot run, the skill checks its draft itself against every mechanical rule, using the values in the thresholds block at the end of this file (house rule).
- This file wins on structure. `voice.md` governs wording: this structure always, written in the voice that file describes.
- "What the checker reads", just before the house rules, says exactly how the checker finds the headline, lede, labels and lists, and which formats skip which checks.

## Principles

### GTP-PRIN-AUDIENCE
- Rule: Before writing, picture one specific reader: someone sharp, pressed for time and interested in the topic, with an actual job and actual needs. Write what that person needs to know, not what you want to say.
- Why: Writing for a crowd blurs the message. A named reader settles what is new, what context to give and what to cut.
- Check: judgment (grader)

### GTP-PRIN-ONE-THING
- Rule: Decide the one point the reader must remember if they keep nothing else. Write it down first as a short claim or figure, never as a question, and keep it under a dozen words.
- Why: Busy readers keep one point at most, so the writer should choose it instead of leaving it to chance.
- Check: judgment (grader)

### GTP-PRIN-SHORT-NOT-SHALLOW
- Rule: Cut words, never substance. Keep the important facts and nuance, and do not oversimplify or talk down to the reader.
- Why: Brevity earns trust only when the reader still gets everything they need.
- Check: judgment (grader)

### GTP-PRIN-AUTHORITY
- Rule: Write only what you understand well enough to say what is new and why it is important. When the source does not make that clear, the skill asks instead of guessing (the asking is a house rule).
- Why: Only someone who understands the topic can distill it accurately. Fog in the writing usually means fog in the thinking.
- Check: judgment (grader)

### GTP-PRIN-HUMAN
- Rule: Write the way you would explain it face to face to a smart friend: plain, direct and warm, never stiff, corporate or lawyered.
- Why: A conversational voice is easier to read, sounds more honest and is more likely to be remembered.
- Check: judgment (grader)

### GTP-PRIN-ORDER
- Rule: Rank the points that have to be made by importance and put the top one first. Cut the list to one or two points if you can; if not, use bullets instead of blocks of text.
- Why: Readers remember the opening point best.
- Check: judgment (grader)

### GTP-PRIN-SELECT
- Rule: Choose for the reader. Include only what is essential to them and drop the rest, instead of handing them everything to sort.
- Why: Careful selection is half of the method. A reader who knows you are picky pays attention when you do include something.
- Check: judgment (grader)

### GTP-PRIN-CUT
- Rule: Test every point: does it belong, and could it be said more simply? Then delete every word, sentence and paragraph that does not earn its place.
- Why: Each cut gives the reader time back.
- Check: judgment (grader)

### GTP-PRIN-STOP
- Rule: Once the point and the support it needs are on the page, end. Do not add a recap, a restatement or padded sign-offs.
- Why: Writers most often waste a reader's time by going on past the point.
- Check: judgment (grader)

### GTP-PRIN-GUARDRAILS
- Rule: Treat these rules as guardrails, not laws. Break one only when the result is clearer for this reader, and when the skill does, it names the rule it bent in the cut note (GTP-HOUSE-CUT-NOTE; that note is a house rule).
- Why: The four core parts do not fit every message. The test is always what serves the reader best.
- Check: judgment (grader)

## Structure

### GTP-STRUCT-CORE
- Rule: Every piece has four parts, in order: a short headline (the tease), a one-sentence lede, a "Why it matters" line, and an optional way to go deeper. Every output gets the first three, short emails included, with three exceptions: already-short input (GTP-HOUSE-ALREADY-SHORT); social posts, which carry one thing and have no headline, lede and "Why it matters" block (GTP-FORMAT-SOCIAL); and speeches and presentations, which use a title plus their own shapes, where the big point plays the lede and the ask or its context plays "Why it matters" (GTP-FORMAT-SPEECH, GTP-FORMAT-SPEECH-SCRIPT, GTP-FORMAT-PRESENTATION, GTP-FORMAT-PRESENTATION-SLIDES, GTP-FORMAT-PRESENTATION-OUTLINE). Try to fit the essentials on one phone screen.
- Why: This fixed shape lets a skimmer get the news and its meaning in seconds, then choose whether to read on.
- Check: judgment (grader)

### GTP-STRUCT-HEADLINE
- Rule: The headline, or the email subject line, has no more than `headline_max_words` (6) words. It is clear, specific and conversational, and it uses strong words. An item label ("1 big thing:", "1 fun thing:") or a label at the start of the headline does not count toward the limit (house rule).
- Why: The headline decides whether anything else gets read, and about six words show in full on a phone.
- Check: mechanical (checker), error, for the word count; judgment (grader) for clarity and strength

### GTP-STRUCT-HEADLINE-PLAIN
- Rule: The headline makes no jokes, no irony and no riddles, and uses no fancy or business words. Make it accurate yet newsy enough that you would read it if someone else had written it.
- Why: Wordplay makes the reader decode the headline instead of deciding to read on.
- Check: judgment (grader)

### GTP-STRUCT-LEDE
- Rule: The first sentence after the headline gives the one thing the reader must know: something new to them, said as directly and briefly as possible. The lede is exactly `lede_max_sentences` (1) sentence.
- Why: The first sentence may be the only one read, so it must carry the main point by itself.
- Check: mechanical (checker), error, for the sentence count; judgment (grader) for content

### GTP-STRUCT-LEDE-DISTINCT
- Rule: The lede adds a detail the headline does not have. It never repeats the headline word for word.
- Why: Repeating the headline wastes the reader's most valuable sentence.
- Check: judgment (grader)

### GTP-STRUCT-LEDE-NO-WINDUP
- Rule: Start with the news or the ask. No apology, pleasantry, anecdote, joke or background comes before it. A short email salutation such as "Team," is allowed; it is not the lede, and it is not a pleasantry opener (house rule).
- Why: Warm-up lines push the point out of the part people actually read.
- Check: judgment (grader)

### GTP-STRUCT-WHY
- Rule: Right after the lede, a bold "Why it matters" label with a colon introduces one sentence, two at most. That sentence tells this reader why the lede is important: what it changes, what it signals, or the larger context.
- Why: Readers rarely know why a new fact matters to them, and they will not work it out for themselves.
- Check: mechanical (checker), warn, when the draft has no label at all, and warn when the "Why it matters" paragraph has three or more sentences (aim for one, two at most); judgment (grader) for placement and content

### GTP-STRUCT-WHY-ADDS
- Rule: State the reason flatly, as a plain claim, and make it bring something the lede lacks: a consequence, a signal or the wider context. Saying the lede again in new words does not count.
- Why: Context that only repeats the news gives the reader nothing new.
- Check: judgment (grader)

### GTP-STRUCT-TOP-TEST
- Rule: Read the headline, lede and "Why it matters" together. If they were all the reader saw, they must still carry the gist.
- Why: For most readers, the top of the message is the whole message.
- Check: judgment (grader)

### GTP-STRUCT-LABELS
- Rule: Introduce each further chunk of essential information with a short label, never with a vague lead-in phrase. Start from the standard labels in `standard_labels`, and use the label that fits the content, for example a numbers label before figures.
- Why: Labels act as signposts, so a skimmer can find their place and see what comes next.
- Check: judgment (grader); for the checker, any bold `Label:` at the start of a line counts as a label (in plain mode, selected by the checker's `--plain` flag, which the skill sets for destinations that cannot show bold (SMS, plain-text email, chat tools without markdown): an ALL-CAPS `LABEL:`), so `standard_labels` is the preferred set, not a whitelist

### GTP-STRUCT-LABEL-CUSTOM
- Rule: Users may define their own versions of the standard labels to fit their voice, field or brand, and the skill may coin a short new label (two to four words) when none of the standard labels fits. A house or coined label is treated exactly like a standard one.
- Why: Labels work best when they suit the writer's own audience.
- Check: judgment (grader)

### GTP-STRUCT-GO-DEEPER
- Rule: When it helps, end with a "Go deeper" line that points to fuller material, such as a link, an attachment or a document, so readers choose whether to read more. Point only to material named in the source.
- Why: An exit to more detail shows thoroughness without forcing the detail on everyone.
- Check: judgment (grader)

## Words

### GTP-WORDS-SENTENCE-LEN
- Rule: Keep sentences short and straight: subject, verb, object. Flag any sentence longer than `sentence_max_words` (20) words (house value; fewer, shorter sentences are better still). Each list item is checked on its own.
- Why: Short sentences are easier to scan and harder to misread.
- Check: mechanical (checker), warn

### GTP-WORDS-WEAK
- Rule: Replace fancy words, journalese and business jargon with the short, plain word you would say out loud. `weak_words` lists common examples.
- Why: Showy words make the writer sound pompous and slow the reader down.
- Check: mechanical (checker), warn, for entries in `weak_words`, matched as a whole word or whole phrase, case-insensitive and accent-insensitive, including simple inflections (-s, -es, -ed, -ing; for words ending in e, -d and -ing with the e dropped ("utilized", "utilizing"); -ies and -ied for words ending in a consonant and y, so "synergy" also matches "synergies"); judgment (grader) for the rest

### GTP-WORDS-FOGGY
- Rule: Replace vague "could", "may" and "might" with what is actually happening (planned, under discussion, expected, feared), but only when the source says which. When the source really is uncertain, keep the uncertainty (that proviso is a house rule).
- Why: Vague modal verbs tell the reader nothing, but turning a real "may" into "will" would change a fact.
- Check: judgment (grader)

### GTP-WORDS-STRONG
- Rule: Prefer short, concrete words the reader can picture, one syllable where possible. After drafting the lede, check each word for a shorter option.
- Why: As a rule of thumb, shorter words hit harder than longer ones, and concrete words beat abstract ones.
- Check: judgment (grader)

### GTP-WORDS-ACTIVE
- Rule: Use active verbs, with someone doing something. In bullets, lead with the verb where you can.
- Why: Active sentences are clearer and shorter than passive ones.
- Check: judgment (grader)

### GTP-WORDS-TRIM
- Rule: Cut adverbs, limp adjectives and filler words.
- Why: They add length without adding meaning.
- Check: judgment (grader)

### GTP-WORDS-DIRECT
- Rule: Say the thing plainly. Do not bury it in hedging clauses, long caveats or side remarks.
- Why: Extra clauses hide the point and make the writer sound unsure.
- Check: judgment (grader)

## Styling

### GTP-STYLE-LABEL-BOLD
- Rule: Labels are bold and end with a colon, for example `**Why it matters:**`. Where bold cannot be shown (SMS, plain-text email, some chat tools), write the label in capital letters instead, for example `WHY IT MATTERS:` (that fallback is a house rule).
- Why: The bold label is the eye-catcher that skimmers scan for. Capital letters do the same job where bold is not available.
- Check: mechanical (checker), warn; both `**Why it matters:**` and `**Why it matters**:` pass; in plain mode, selected by the checker's `--plain` flag, which the skill sets for destinations that cannot show bold (SMS, plain-text email, chat tools without markdown), an ALL-CAPS label with a colon passes; curly apostrophes are normalized before matching, and label matching is case-insensitive

### GTP-STYLE-BOLD
- Rule: Bold the few names, figures or words a skimmer must not miss. Keep bold rare, because when everything is bold nothing stands out (the restraint is our inference).
- Why: Many readers read only the bold text, so it should carry the key points.
- Check: judgment (grader)

### GTP-STYLE-BULLETS
- Rule: Put three or more figures or connected points in bullets, not in a block of text.
- Why: Bullets break up the text and let a skimmer pick out each fact.
- Check: judgment (grader)

### GTP-STYLE-BULLET-ONE-IDEA
- Rule: Each bullet holds one idea and stays short, ideally leading with an active verb or the key figure.
- Why: One idea per bullet keeps each point easy to spot.
- Check: judgment (grader)

### GTP-STYLE-PARAGRAPH-LEN
- Rule: A paragraph has at most `paragraph_max_sentences` (3) sentences; two or three is the most a reader takes in at a glance. A bullet or numbered list is not a paragraph and is exempt.
- Why: Long paragraphs are the blocks of text that make skimmers give up.
- Check: mechanical (checker), warn

### GTP-STYLE-BREAK-UP
- Rule: Avoid long runs of plain paragraphs one after another. Break them up with labels, bullets, bold and, where the medium allows, a chart.
- Why: Varied texture keeps a skimming eye moving down the page.
- Check: judgment (grader)

## Emoji

### GTP-EMOJI-DEFAULT
- Rule: Emoji are allowed, used with restraint where they help. One emoji can flag the topic or mood of an item, a recurring emoji can mark a recurring item so readers spot it, and one in a subject line helps a message stand out in an inbox.
- Why: A well-chosen emoji is a fast cue that saves the reader time, and overuse as the way to look silly.
- Check: judgment (grader)

### GTP-EMOJI-USE
- Rule: Use emoji sparingly, as a signpost for the topic or tone at the start of a headline, subject line or item. Never use one in place of words the reader needs, and never stack several where one will do.
- Why: One well-placed emoji sets the reader's expectations quickly; too many make the writer look silly.
- Check: judgment (grader)

## Formats

### GTP-FORMAT-UPDATE
- Rule: A work update (status note, memo, team or project update) follows GTP-STRUCT-CORE: the biggest change in the lede, a "Why it matters" line for the team, then the other items in order of importance under labels. Write it with candor, and tie items to the team's goals when the source does.
- Why: Updates written this way keep people aligned and are actually read, while padded or spun updates are ignored.
- Check: judgment (grader)

### GTP-FORMAT-UPDATE-SERIES
- Rule: A recurring update (for example weekly) keeps the same template and order each time, so readers know where to look and the updates read as one story over time.
- Why: A predictable template and rhythm make regular updates easy to scan and build a record of decisions.
- Check: judgment (grader)

### GTP-FORMAT-EMAIL
- Rule: The subject line follows GTP-STRUCT-HEADLINE and is short, direct and urgent. After a short greeting such as "Team,", the first sentence is the news or the ask, followed by a bold "Why it matters" (even in a short email), then supporting data in bullets with key names and figures in bold, and a "Thanks," sign-off.
- Why: Most email is skimmed or skipped, so the news and the ask must survive a glance.
- Check: judgment (grader)

### GTP-FORMAT-EMAIL-ACTION
- Rule: When the reader must do something, name the action in its own labeled line near the top and give the steps as a numbered list. Include owners and deadlines only as the source states them.
- Why: A clearly labeled action with numbered steps gets done without a reply asking what to do.
- Check: judgment (grader)

### GTP-FORMAT-NEWSLETTER
- Rule: Give the newsletter a short name of one or two words and open with a count line showing the number of words, the reading time and the number of items. The first item is labeled "1 big thing" with a tight headline; the other items follow in order of importance, and it may end with something light under a label such as "1 fun thing". Each item starts with a `##` (or `###`) heading that holds its headline, and the count line is the line directly after the name.
- Why: The name, the count line and the ranked items tell readers at once what they are committing to and what matters most.
- Check: judgment (grader)

### GTP-FORMAT-NEWSLETTER-LENGTH
- Rule: A newsletter has five to ten items. Under 1,000 words in total is ideal, and over 1,200 is too long; each item is 200 words at most, with links for anyone who wants more.
- Why: Readers drop off sharply after about 200 words per item, and more than ten items stops feeling like a newsletter.
- Check: judgment (grader); these numbers are not in the checker thresholds in v1

### GTP-FORMAT-NEWSLETTER-ITEM
- Rule: Each newsletter item is a small piece of its own: headline, one-sentence lede, "Why it matters", then labels and bullets.
- Why: Readers scan item by item, so each item must work on its own.
- Check: judgment (grader)

### GTP-FORMAT-MEETING
- Rule: A meeting agenda goes out before the meeting. Under a title line, it gives the objective in one direct sentence, why it matters for this group, an agenda of three bullets at most, and the decisions the meeting must make.
- Why: Most of a meeting's quality is set by the preparation, and people come ready when they know the goal and the decisions needed.
- Check: judgment (grader)

### GTP-FORMAT-MEETING-NOTES
- Rule: Meeting notes go out soon after the meeting. Under a title line, open with the outcome in one sentence and a "Why it matters" line, then give bulleted takeaways, decisions and next steps; each next step has an owner and a due date when the source gives them.
- Why: A quick follow-up fixes what was decided and who owns it, and it often draws out points that save another meeting.
- Check: judgment (grader)

### GTP-FORMAT-MEETING-LENGTH
- Rule: Never change a time or length the source gives. If the user asks the skill to suggest a length, propose a short one: 20 minutes is usually enough, offers 25 or 50 minutes for back-to-back days and 5 to 10 minutes for micro-meetings, and says to wrap up with 2 minutes left.
- Why: Meetings default to 30 minutes or more out of habit, not need.
- Check: judgment (grader)

### GTP-FORMAT-SOCIAL
- Rule: A social post makes a single point: one fresh fact, one number worth remembering or one quote that surprises. It offers value up front rather than a request to click or purchase, sets data as short stacked lines, and pairs with a clean, simple image where the platform is visual.
- Why: A post gets a split second in a feed, and posts that give value get engagement.
- Check: judgment (grader)

### GTP-FORMAT-SOCIAL-PLATFORM
- Rule: Fit the platform. Text-first, fast platforms reward facts, data, quotes and breaking news; image-first platforms need an arresting image with very little text; feed platforms reward a provocative but accurate angle.
- Why: Each platform shows and ranks posts differently, so the same point needs a different shape on each.
- Check: judgment (grader)

### GTP-FORMAT-SPEECH
- Rule: Build a speech around one big thought in one short sentence of 15 words or fewer, and shorter is better. Open with one short real story, say the big thought outright, give a spoken "Why it matters", back it with a few numbered stats or stories, restate the thought at the end and thank the audience.
- Why: Listeners keep one point at most, and they keep it only if you name it, repeat it and give it a clear arc.
- Check: judgment (grader)

### GTP-FORMAT-SPEECH-SCRIPT
- Rule: Write a speech as a short script in this order: a title, the opening story, the big thought word for word, its "Why it matters", the supporting points numbered and announced by count, then the closing restatement and thanks. Use only stories and stats from the source; if there is no story, leave a marked placeholder for the speaker instead of inventing one.
- Why: A fixed order keeps the speaker on track, and a made-up anecdote would put false facts in the speaker's mouth.
- Check: judgment (grader); the title is checked against `headline_max_words`

### GTP-FORMAT-PRESENTATION
- Rule: Start from the outcome you want, sharpened to about six words and supported by three to five points in order. Open with the big idea, end by restating it, and make the final slide the ask.
- Why: One big idea with three to five points is what audiences can follow, and a deck that never states its ask rarely gets it.
- Check: judgment (grader)

### GTP-FORMAT-PRESENTATION-SLIDES
- Rule: Each slide carries one message a viewer can take in within about 3 seconds, with minimal text (a slide with over 20 words needs another pass), one font and visual style, and pictures paired with a few words. Keep the deck short: aim for five or six slides and never go past a dozen.
- Why: Text-heavy slides compete with the speaker for the audience's attention, and images are remembered far better than words alone.
- Check: judgment (grader); slide titles are checked against `headline_max_words`

### GTP-FORMAT-PRESENTATION-OUTLINE
- Rule: Write a deck as a slide-by-slide outline: a title slide with the big idea, one slide per supporting point with a short title and a few one-sentence bullets, and a final slide that states the ask and restates the big idea. Each slide title is a `##` heading.
- Why: An outline in slide order is what the user can paste into a deck, and it makes the one-message-per-slide rule easy to see.
- Check: judgment (grader)

### GTP-FORMAT-VISUAL
- Rule: Start a visual from one strong concept and remove every element that does not serve it. Set a clear hierarchy so the most important cue is seen first, keep everything legible and uncluttered, and judge the result as a first-time viewer would.
- Why: Clutter and abstraction lose viewers the same way extra words lose readers.
- Check: judgment (grader)

## Inclusive language

### GTP-INCL-PLAIN
- Rule: Use plain, clear language and short, direct sentences. Drop insider shorthand and fancy clauses so that readers with learning differences, and readers whose first language is not English, can follow.
- Why: Clear writing reaches the whole audience, while dense or abstract writing shuts some readers out.
- Check: judgment (grader)

### GTP-INCL-IDENTITY
- Rule: Describe people the way they describe themselves. Use the identity terms and pronouns the source gives, and never guess them or add them.
- Why: Specific, self-chosen terms are accurate and respectful, while guessed ones are neither.
- Check: judgment (grader)

### GTP-INCL-RELEVANCE
- Rule: Mention race, ethnicity, religion, nationality or disability only when it matters to the point, and cut descriptors that lean on stereotypes. Test a sentence by trading the group it names for a different group and checking that it still reads as neutral.
- Why: Irrelevant descriptors reinforce stereotypes, and leaving them out is also simply tighter writing.
- Check: judgment (grader)

### GTP-INCL-SECOND-READ
- Rule: When the content is sensitive, suggest that the user have someone with a different background read it before sending.
- Why: Every writer has blind spots, and a reader with other experiences catches what the writer cannot.
- Check: judgment (grader)

## Final review

### GTP-REVIEW-ACCURATE
- Rule: Compare the draft with the source, and restore any detail or nuance the reader needs that the edit dropped.
- Why: Cutting must not change or thin out the meaning.
- Check: judgment (grader)

### GTP-REVIEW-COHESIVE
- Rule: Read the draft through for flow. If cutting has made it choppy, put back the most important connecting words.
- Why: Brevity that reads as disjointed costs the reader more effort, not less.
- Check: judgment (grader)

### GTP-REVIEW-HUMAN
- Rule: Keep a voice. If the draft reads curt or clipped, put a little warmth back.
- Why: Early attempts often cut too far, and a curt draft sounds cold.
- Check: judgment (grader)

### GTP-REVIEW-READER-TEST
- Rule: Read the draft aloud, then ask two questions. If the reader saw only this, would it be the point you want them to keep? If someone else had written it, would you bother to read it?
- Why: Reading as a stranger catches buried points and dull openings.
- Check: judgment (grader)

## What the checker reads

This section tells the checker (and the skill, when it self-checks) how to read a draft. It describes inputs, not new rules.

- **Only the draft.** The checker sees the draft and nothing else. The audience line (GTP-HOUSE-AUDIENCE-LINE) and the cut note (GTP-HOUSE-CUT-NOTE) are written outside the draft and are not checked.
- **Format.** The checker is told the format, one of `v1_formats` (for example `--format email`); without it, the draft is read as an `update`. Two more inputs come from flags: `--plain` selects plain mode (ALL-CAPS labels instead of bold), and `--allow N` passes a number the fidelity check must accept (exemption (d) in GTP-HOUSE-FIDELITY-NUMBERS).
- **Headline.** The headline is the first non-empty line, after skipping a leading `Subject:` prefix. Leading `#` marks and `**` are stripped. An item label ("1 big thing:", "1 fun thing:") or a label at the start of the headline does not count toward `headline_max_words`.
- **Email greeting and sign-off.** In an email, a short salutation line right after the headline (one to four words ending in a comma, such as "Team,") is skipped, and the lede is the first paragraph after it. A closing sign-off line ("Thanks,") and an optional name line after it (such as "-Sam") are skipped too.
- **Lede.** The lede is the first non-empty paragraph after the headline (and after the salutation, in an email).
- **Labels.** Any bold `Label:` (or `**Label**:`) at the start of a line counts as a label, not only the ones in `standard_labels`. In plain mode, selected by the checker's `--plain` flag, which the skill sets for destinations that cannot show bold (SMS, plain-text email, chat tools without markdown), an ALL-CAPS `LABEL:` at the start of a line counts instead. Matching is case-insensitive and treats curly and straight apostrophes alike.
- **Label lines start new blocks.** A line that starts with a label always starts a new paragraph, even with no blank line before it, so a label line typed straight under the lede is not counted as part of the lede.
- **Plain mode markup.** In plain mode the checker warns (GTP-STYLE-LABEL-BOLD) on any `**` and on any line that starts with a `#` heading mark, because the destination shows them as literal characters. Lines inside fenced code blocks are skipped. This applies to drafts of every length, including those under `short_note_max_words`.
- **Lists.** A bullet or numbered list is not a paragraph. Each list item is checked on its own for sentence length, and lists are exempt from `paragraph_max_sentences`.
- **Already-short drafts.** This is the checker's proxy only; the skill judges "already short" from the input (GTP-HOUSE-ALREADY-SHORT), and a long input condensed below the threshold still gets "Why it matters". A draft of `short_note_max_words` (40) words or fewer, headline included, skips the GTP-STRUCT-WHY and GTP-STYLE-LABEL-BOLD checks. GTP-STRUCT-HEADLINE and GTP-STRUCT-LEDE still apply (GTP-HOUSE-ALREADY-SHORT).
- **Format exemptions from GTP-STRUCT-HEADLINE, GTP-STRUCT-LEDE and GTP-STRUCT-WHY:**
  - `update` and `email`: all three apply.
  - `social`: none of the three apply; the first line is the post itself (GTP-FORMAT-SOCIAL).
  - `meeting`: the title line is the headline; the lede is the one-sentence objective (agenda) or the one-sentence outcome (notes); all three apply.
  - `newsletter`: the newsletter name and the count line are not checked as a headline or lede. The name is the first non-empty line. The count line is the line directly after it that contains both a word count and a reading time (for example "650 words, 2½ min"). Each item starts at a `##` or `###` heading and is checked as its own piece: headline (label words excluded), lede and "Why it matters".
  - `speech` and `presentation`: only GTP-STRUCT-HEADLINE applies, to the title and to each `##` or `###` heading (slide titles); GTP-STRUCT-LEDE and GTP-STRUCT-WHY are left to the grader.
- **Bendable and unbendable rules.** GTP-PRIN-GUARDRAILS and GTP-HOUSE-ALREADY-SHORT allow departures from the guardrail rules. When the skill bends a rule the checker enforces, it names that rule in the cut note (GTP-HOUSE-CUT-NOTE). Two errors may never be bent: GTP-HOUSE-NO-DASH and GTP-HOUSE-FIDELITY-NUMBERS.

## House rules

These rules are firm. They protect accuracy and set the house style. Where one conflicts with another rule, the house rule wins.

### GTP-HOUSE-NO-DASH
- Rule: Output never contains an em dash or an en dash. Use a comma, period, colon or parentheses, or rewrite the sentence; for ranges write "to" (5 to 10), and do not fake a dash with a spaced hyphen. Exact quotes are the one place dashes are swapped, not rewritten (see GTP-HOUSE-PRECISION).
- Why: House style. Dashes read badly in plain text and invite run-on sentences.
- Check: mechanical (checker), error, for U+2013 (en dash) and U+2014 (em dash) only; a spaced hyphen used as a dash is judgment (grader) only, and markdown list markers ("- item") are never flagged

### GTP-HOUSE-FIDELITY-NUMBERS
- Rule: Every content number in the draft (amounts, percentages, counts, dates, times) appears in the source with the same value; the skill never rounds, recalculates or adds one. Numbers the skill derives about the draft itself are exempt: list markers, the count line, the "1 big thing" and "1 fun thing" labels, meeting lengths the user asked for, and a count of the draft's own points, items, steps or slides ("three reasons"). The format may change: "12 percent" may become "12%", "$4.2M" may become "4.2 million dollars", and number words may become digits ("three" to "3").
- Why: A changed number is a false statement, and readers act on numbers.
- Check: mechanical (checker), error, when run with `--source`; judgment (grader) otherwise. Before comparing, the checker normalizes number words one to twenty, the words thousand, million and billion, and the suffixes K, M and B to their values, and drops `$`, `,` and `%`. Five kinds of number are exempt, because the skill derives them about the draft itself: (a) list markers at the start of a line ("1.", "2)"); (b) the count line (GTP-INFO-COUNT, GTP-FORMAT-NEWSLETTER); (c) the item labels "1 big thing" and "1 fun thing"; (d) meeting lengths the user asked the skill to suggest (GTP-FORMAT-MEETING-LENGTH), which the checker receives as `--allow` numbers; (e) a count of the draft's own points, items, steps or slides (for example "three reasons", "5 things"): a number, as a digit or a number word, immediately followed by one of the plural nouns reasons, points, things, steps, items, takeaways, slides, ideas, questions or changes is exempt when it equals the number of list items or of `##`/`###` headings in the draft. Every other number stays strict.

### GTP-HOUSE-FIDELITY-FACTS
- Rule: Never invent facts, significance, names, dates, quotes, links, owners or next steps. If the source does not say why something matters, write only what the source supports, or ask the user, instead of making up a reason.
- Why: The skill's value depends on the reader trusting that the short version says only what the long one said.
- Check: judgment (grader)

### GTP-HOUSE-PRECISION
- Rule: Text whose exact wording matters, such as contract clauses, legal notices, code, commands or direct quotes, is never compressed. Quote it exactly and summarize around it, or tell the user it should not be condensed. The no-dash rule (GTP-HOUSE-NO-DASH) still wins inside an exact quote, by character substitution only: an en dash becomes "-" and an em dash becomes "--", no other word or mark changes, and the cut note says the dashes in the quoted text were swapped for hyphens and the wording is otherwise unchanged.
- Why: Paraphrasing precise text can change its legal or technical meaning.
- Check: judgment (grader)

### GTP-HOUSE-CUT-NOTE
- Rule: After the draft, add one line naming any substantive content that was cut (facts, caveats, items), or saying that nothing of substance was cut. If the skill bent a rule the checker enforces, the same line names that rule.
- Why: The user can put back anything that mattered, and nothing disappears silently.
- Check: judgment (grader)

### GTP-HOUSE-AUDIENCE-LINE
- Rule: Infer the audience and destination from the request and the source, and state that assumption in one line above the draft. Ask first only when there is no clue at all.
- Why: The audience shapes every choice (GTP-PRIN-AUDIENCE), and stating the assumption lets the user correct it in one step.
- Check: judgment (grader)

### GTP-HOUSE-ALREADY-SHORT
- Rule: If the input is already brief, such as a two-line chat note, use a light touch: tighten it and add a headline, but add no "Why it matters" or other labels unless there is real significance to state. The skill decides "already short" from the input, not the draft: a long input condensed below 40 words still gets "Why it matters". The checker cannot see the input, so it uses the draft length as a proxy: a draft of `short_note_max_words` (40) words or fewer, headline included, skips the label checks.
- Why: Adding structure to a short note makes it longer, which defeats the purpose.
- Check: mechanical (checker): drafts at or under `short_note_max_words` skip the GTP-STRUCT-WHY and GTP-STYLE-LABEL-BOLD checks, while GTP-STRUCT-HEADLINE and GTP-STRUCT-LEDE still apply; judgment (grader) for the light touch

### GTP-HOUSE-MULTI-TOPIC
- Rule: When the input covers several unrelated topics, either lead with the one most important topic and list the rest under a clear label, or offer to split them into separate messages. Never merge them into one muddled headline.
- Why: One headline cannot carry unrelated news, and the whole method rests on one big thing.
- Check: judgment (grader)

### GTP-INFO-COUNT
- Rule: Report the draft's word count and its reading time at `reading_wpm` (265) words per minute, rounded to the nearest half minute with a minimum of half a minute, and shown in this form: "2½ min", or "3 min" for a whole number. For newsletters, the count line also goes at the top of the draft (GTP-FORMAT-NEWSLETTER).
- Why: Telling readers up front what you are asking of their time is itself a habit of brief writing, and the count shows the user how much was saved.
- Check: mechanical (checker), info

## Checker thresholds

The block below is the single source for every value the checker uses. `sentence_max_words` and `short_note_max_words` are house values. `weak_words` holds common examples of fancy or vague words; "could", "may" and "might" stay out and GTP-WORDS-FOGGY covers them by judgment. `v1_formats` is the v1 list; visuals come later. Labels use plain ASCII apostrophes.

<!-- checker-thresholds -->
```json
{
  "headline_max_words": 6,
  "lede_max_sentences": 1,
  "sentence_max_words": 20,
  "paragraph_max_sentences": 3,
  "reading_wpm": 265,
  "standard_labels": [
    "Why it matters",
    "Go deeper",
    "The big picture",
    "By the numbers",
    "The bottom line",
    "What's next",
    "The backstory",
    "Catch up quick",
    "What we're watching",
    "What we're hearing",
    "Zoom in",
    "Zoom out",
    "Between the lines",
    "The context",
    "What's happening",
    "The other side",
    "Reality check"
  ],
  "weak_words": [
    "elucidate",
    "vociferous",
    "prevaricate",
    "didactic",
    "conundrum",
    "disconcerting",
    "salient",
    "conclave",
    "vicissitude",
    "quintessential",
    "verisimilitude",
    "discourse",
    "posit",
    "dearth",
    "paucity",
    "obfuscate",
    "ubiquitous",
    "veracity",
    "altercation",
    "vehement",
    "disseminate",
    "raison d'etre",
    "price point",
    "core competency",
    "retribution",
    "utilize",
    "leverage",
    "synergy",
    "going forward",
    "in order to",
    "circle back",
    "delve"
  ],
  "v1_formats": ["update", "email", "newsletter", "meeting", "social", "speech", "presentation"],
  "short_note_max_words": 40
}
```
