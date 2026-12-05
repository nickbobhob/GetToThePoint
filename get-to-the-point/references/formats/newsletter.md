# Format: newsletter

Main rules: GTP-FORMAT-NEWSLETTER, GTP-FORMAT-NEWSLETTER-ITEM and GTP-FORMAT-NEWSLETTER-LENGTH. Checker: `--format newsletter`.

## When to use it

A digest of several items for a team or a list, sent once or on a schedule.

## Structure, in order

1. **Name.** One or two words, on the first line.
2. **Count line.** On the line directly after the name: the word count, the reading time and the number of items, for example `480 words, 2 min, 6 items` (GTP-INFO-COUNT). Run the checker, take the count from its `info` line, update the count line, and run it again until the count holds.
3. **Items.** Each item starts with a `##` heading that holds its headline. The first is `## 1 big thing: ...`. The rest follow in order of importance, and the last may be `## 1 fun thing: ...` for something light. The label does not count toward the 6 headline words.
4. **Each item is a small piece of its own** (GTP-FORMAT-NEWSLETTER-ITEM):
   - a one-sentence lede, then a blank line
   - a bold "Why it matters" using a reason the input gives
   - any other labels and bullets it needs

   Every item needs at least one bold label. A light item, such as "1 fun thing", may skip "Why it matters" when the input gives no reason, and uses another label instead. Never invent a reason to fill the slot (GTP-HOUSE-FIDELITY-FACTS).

## Length

- Five to ten items.
- Under 1,000 words in total is ideal, and over 1,200 is too long.
- At most 200 words per item, with a "Go deeper" link for anyone who wants more, when the input gives one.

**Counting items in prose.** Put the number directly before the noun ("five items", not "five short items"). The checker accepts the count only in that position and only when it matches the number of `##` headings.

**Recurring newsletters.** Keep the same name, labels and item order each time (GTP-FORMAT-UPDATE-SERIES).

## Example

The input, a set of notes for the week:

```before
Notes for this week's team newsletter:
- The new ticket system went live on Monday. Average first response time dropped from 9 hours to 4 hours in its first 3 days. Slow first replies were the top complaint in last quarter's customer survey. Old tickets stay readable until March 31.
- We hired two support engineers, starting on the 12th. They will cover the evening queue, which has had no dedicated staff since spring.
- The on-call rotation changes next month: shifts go from 7 days to 4 days, because people said week-long shifts were burning them out.
- Security training is due by Friday, and 62 percent of the team has finished it. Anyone who misses it loses access to the customer database until they complete it.
- The office plant swap is Thursday at 3 pm in the kitchen. Bring a cutting and take one home. The last two swaps drew about 20 people each.
```

The rewrite:

```example
Ops Brief
176 words, ½ min, 5 items

## 1 big thing: Faster first replies

The new ticket system cut average first response time from 9 hours to 4 in its first 3 days.

**Why it matters:** Slow first replies were the top complaint in last quarter's customer survey.

**Good to know:** Old tickets stay readable until March 31.

## Two engineers join support

Two new support engineers start on the 12th.

**Why it matters:** They will cover the evening queue, which has had no dedicated staff since spring.

## On-call shifts get shorter

On-call shifts drop from 7 days to 4 starting next month.

**Why it matters:** The team said week-long shifts were burning people out.

## Security training due Friday

So far, 62 percent of the team has finished it.

**Why it matters:** Anyone who misses the deadline loses customer database access until they complete it.

## 1 fun thing: Plant swap Thursday

Bring a cutting to the kitchen Thursday at 3 pm and take one home.

**Good to know:** The last two swaps drew about 20 people each.
```

Delivered with `For: the ops team, as the weekly newsletter.` above it and `Cut: nothing of substance.` below it.
