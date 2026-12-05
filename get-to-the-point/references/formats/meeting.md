# Format: meeting

Main rules: GTP-FORMAT-MEETING, GTP-FORMAT-MEETING-NOTES and GTP-FORMAT-MEETING-LENGTH. Checker: `--format meeting`.

## When to use it

Two shapes share this format:
- an **agenda**, sent before the meeting
- **notes**, sent soon after it

Pick the one the request asks for.

## Agenda: structure, in order

1. **Title line.** At most 6 words; it is the headline (GTP-STRUCT-HEADLINE).
2. **Objective.** One direct sentence saying what the meeting must achieve. It is the lede, so give it no label. Leave a blank line after it.
3. **Why it matters** for this group, in one sentence the input supports.
4. **Agenda:** three bullets at most (GTP-FORMAT-MEETING).
5. **Decisions needed:** the decisions the meeting must make.

## Notes: structure, in order

1. **Title line.** At most 6 words.
2. **Outcome.** One sentence with the main result. It is the lede, so give it no label. Leave a blank line after it.
3. **Why it matters**, in one sentence the input supports.
4. **Takeaways**, **Decisions** and **Next steps** as bulleted lists under bold labels. Give each next step an owner and a due date only when the input names them. When it does not, say the owner is open instead of guessing (GTP-FORMAT-MEETING-NOTES, GTP-HOUSE-FIDELITY-FACTS). Leave out a label the input gives nothing for. When the outcome sentence already states the only decision, do not repeat it under **Decisions:** (GTP-PRIN-CUT).

## Length

- Short enough to read before the meeting starts, or in a minute after it ends.
- Sentences of 20 words or fewer, and paragraphs of 3 sentences or fewer.

**Meeting length.** Never change a time or length the input gives. If the user asks you to suggest a length, use the figures in GTP-FORMAT-MEETING-LENGTH and pass that number to the checker with `--allow N`, last on the command line.

**Counting.** When the draft counts its own items ("three questions"), put the number directly before the noun so the checker can match it to the list.

## Example: agenda

The input, a request for an invite:

```before
Can you draft the invite for Tuesday's meeting with the warehouse and finance leads? We need to pick a vendor for the new forklifts. Two bids are in, one at $210,000 and one at $185,000, but the cheaper one has a 12 week lead time versus 6 weeks for the other. The current lease ends August 31 so whatever we pick has to arrive before then. The meeting is 30 minutes. Agenda is roughly: review the two bids, talk through the lead time risk, decide.
```

The rewrite:

```example
Pick the forklift vendor Tuesday

We will choose one of the two forklift bids in this 30 minute meeting.

**Why it matters:** The current lease ends August 31, so the new forklifts must arrive before then.

**Agenda:**
- Review the bids: $210,000 with a 6 week lead time, and $185,000 with a 12 week lead time.
- Talk through the lead time risk.
- Decide.

**Decision needed:** Which bid gets the order.
```

Delivered with `For: the warehouse and finance leads, as a meeting invite.` above it and `Cut: nothing of substance.` below it.

## Example: notes

The input, rough notes after the same meeting:

```before
Notes from today's forklift meeting. We went with the $210,000 bid because the 12 week lead time on the cheaper one would land after the lease ends on August 31. Finance will check whether the extra $25,000 can come from the equipment reserve, and they'll report back by Friday. The warehouse lead will sign the order once finance confirms. Someone raised training for the new models. The vendor includes a half day of training, and we need to schedule it after delivery. Nobody owns that yet.
```

The rewrite:

```example
Forklift order goes to higher bid

We picked the $210,000 bid because the cheaper bid's 12 week lead time would miss the August 31 lease end.

**Why it matters:** The order costs an extra $25,000, and finance is checking whether the equipment reserve can cover it.

**Takeaways:**
- The vendor includes a half day of training on the new models.

**Next steps:**
- Finance reports back on the equipment reserve by Friday.
- The warehouse lead signs the order once finance confirms.
- Schedule the training after delivery. No owner yet.
```

The outcome sentence is the only decision, so there is no separate **Decisions:** list. Delivered with `For: the meeting attendees, as follow-up notes.` above it and `Cut: nothing of substance.` below it.
