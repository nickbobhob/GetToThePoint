# Format: speech

Main rules: GTP-FORMAT-SPEECH and GTP-FORMAT-SPEECH-SCRIPT. Checker: `--format speech`.

## When to use it

A talk, toast, all-hands slot or other remarks someone will say out loud.

## Structure, in order

Write a short script. Bold labels mark each part for the speaker. The words after each label are what the speaker says.

1. **Title.** At most 6 words, as a `#` heading (GTP-STRUCT-HEADLINE).
2. **Opening story.** One short, real story from the input. If the input has none, write a marked placeholder such as `[Story: a real moment from this year, told by the speaker]`. Never invent one (GTP-FORMAT-SPEECH-SCRIPT, GTP-HOUSE-FIDELITY-FACTS).
3. **Big thought.** The one point, said outright in one short sentence of 15 words at most, and shorter is better (GTP-FORMAT-SPEECH).
4. **Why it matters.** Say it out loud: the spoken line itself states why it matters, using a reason the input gives. GTP-STRUCT-CORE lets the ask or its context stand in for "Why it matters" in a speech, but GTP-FORMAT-SPEECH asks for it outright, so the speaker always says it.
5. **Supporting points.** A few stats or stories from the input, numbered and announced by count, such as **Three points from this year:**. Put the count word directly before the noun. Write "three points", never "three quick points", because the checker accepts the count only in that position. It also accepts only the nouns reasons, points, things, steps, items, takeaways, slides, ideas, questions or changes, and only when the count matches the numbered list.
6. **Close.** Restate the big thought, then thank the audience.

## Voice

Use the spoken section of `references/voice.md`:
- his opener ("All right, so")
- at most one "right?" check
- "like I said" to flag the restated big thought

Leave out filler words and self-corrections.

## Length

- Keep the script short. The speaker fills in around it.
- Spoken sentences of 20 words or fewer, and paragraphs of 3 sentences or fewer.
- If the user gives a time slot, keep it as given. Do not work out a word count from it.

## Example

The input, notes for a short talk:

```before
I need to give a 3 minute talk at the all-hands on our support team's year. Main thing I want them to remember: answering fast is what keeps customers. Why it matters: customers who got a reply within 2 hours renewed at 91 percent, versus 78 percent for everyone else. Facts: we answered 52,000 tickets this year. Median first reply went from 9 hours to 2 hours. The night shift we added in spring now covers the early morning rush. Story: in March a bakery owner wrote in at 6 am because her card reader died before opening, an agent on our night shift fixed it in 20 minutes, and the owner still sends us a photo of her first loaf every month.
```

The rewrite:

```example
# Fast answers keep our customers

**Opening story:** All right, so, a story from March. A bakery owner wrote in at 6 am because her card reader died before opening. Our night shift fixed it in 20 minutes.

She still sends us a photo of her first loaf every month.

**Big thought:** Answering fast is what keeps customers.

**Why it matters:** Here's why it matters. Customers who got a reply within 2 hours renewed at 91 percent, everyone else at 78 percent.

**Three points from this year:**
1. We answered 52,000 tickets.
2. Our median first reply went from 9 hours to 2 hours.
3. The night shift we added in spring now covers the early morning rush.

**Close:** So, like I said, answering fast is what keeps customers. Thank you all.
```

Delivered with `For: the whole company, as a 3 minute all-hands talk.` above it and `Cut: nothing of substance.` below it.
