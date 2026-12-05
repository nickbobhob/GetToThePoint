# Format: presentation

Main rules: GTP-FORMAT-PRESENTATION, GTP-FORMAT-PRESENTATION-SLIDES and GTP-FORMAT-PRESENTATION-OUTLINE. Checker: `--format presentation`.

## When to use it

A slide deck or presentation. The output is a slide-by-slide outline the user can paste into a deck.

## Structure, in order

Start from the outcome the presenter wants, sharpened to about six words. That is the big idea.

1. **Title slide.** A `##` heading with the big idea, plus one bullet saying who is asked for what.
2. **One slide per supporting point**, three to five of them, in order of importance. Each has a short `##` title and a few one-sentence bullets.
3. **Final slide.** It states the ask and restates the big idea.

Every slide title is a `##` heading of at most 6 words (GTP-STRUCT-HEADLINE). Each slide carries one message a viewer can take in within about 3 seconds.

**Big idea and ask.** The title slide's big idea plays the lede, and the ask on the final slide, or its context, plays "Why it matters" (GTP-STRUCT-CORE).

**Counting.** When a slide counts the deck's own parts ("three reasons"), put the number directly before the noun. The checker accepts the count only in that position, and only when it matches the number of `##` slide titles or of bullets in a list.

## Length

- Aim for five or six slides, and never more than a dozen.
- A slide with more than 20 words needs another pass.
- Use one font and one visual style. Pair pictures with a few words. Suggest an image only where it carries the message, and never invent data for a chart.

**Talk track.** If the user wants speaker notes, write them in the spoken voice from `references/voice.md`, under each slide's bullets.

## Example

The input, notes for a pitch to leadership:

```before
I'm presenting to the leadership group next week to ask for approval to replace our daily 30 minute standup with a written check-in, for a 6 week trial. The team is 12 people, so the standup costs about 30 hours of meeting time a week across everyone. In a survey, 10 of 12 said the standup mostly repeats what is already in the tracker. Two other teams have switched to written check-ins already and kept their delivery dates. We'd keep one live meeting on Mondays. At the end of the trial we would report back on delivery dates and survey results. I want them to approve the trial.
```

The rewrite:

```example
## Swap daily standups for written check-ins
- A request to leadership: approve a 6 week trial.

## Standups cost about 30 hours weekly
- 12 people meet for 30 minutes every day.

## Most say it repeats the tracker
- 10 of 12 said so in our survey.

## Two teams already switched
- Both kept their delivery dates.

## Approve a 6 week trial
- Swap the daily standup for a written check-in.
- Keep one live meeting on Mondays.
- Report back on delivery dates and survey results at the end.
```

Delivered with `For: the leadership group, as a slide outline.` above it and `Cut: nothing of substance.` below it.
