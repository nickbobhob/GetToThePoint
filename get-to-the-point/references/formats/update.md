# Format: update

Main rules: GTP-FORMAT-UPDATE and GTP-FORMAT-UPDATE-SERIES. Checker: `--format update`.

## When to use it

Status notes, memos, team or project updates, and chat or text messages. It is also the default when nothing in the request points to another format.

## Structure, in order

1. **Headline.** At most 6 words, plain and specific (GTP-STRUCT-HEADLINE).
2. **Lede.** One sentence with the biggest change (GTP-STRUCT-LEDE). Leave a blank line after it.
3. **Why it matters.** A bold label, then one sentence, two at most, on what the change means for the team (GTP-STRUCT-WHY). Use only a reason the input gives.
4. **Other items**, in order of importance, each under a bold label such as **By the numbers:**, **What's next:** or a coined label (GTP-STRUCT-LABELS). Tie items to the team's goals when the input does.
5. **Unrelated items** go last under a clear label such as **Separate note:** (GTP-HOUSE-MULTI-TOPIC). If there are several, offer to split them.
6. **Go deeper**, optional, only for material the input names (GTP-STRUCT-GO-DEEPER).

## Length

- Aim for one phone screen.
- Sentences of 20 words or fewer, and paragraphs of 3 sentences or fewer.
- Three or more figures or points go in bullets.

A recurring update keeps the same labels in the same order every time, so readers know where to look (GTP-FORMAT-UPDATE-SERIES).

**Candor.** Say plainly what slipped or went wrong, with no spin (GTP-FORMAT-UPDATE).

**Plain mode.** For a text message or chat without markdown, write labels in capital letters and run the checker with `--plain` (GTP-STYLE-LABEL-BOLD).

## Example

The input, a long note with figures and one unrelated item:

```before
Hi all, just a quick note on where things are with the warehouse lighting project, sorry this is a bit long. So we finished swapping the old lights for LED fixtures in bays 1 through 4 last Thursday, which was ahead of the plan we set in March. The electricians say the new fixtures draw about 40 percent less power, and the first meter reading after the swap came in at 6,200 kWh compared with 10,300 kWh for the same week last year. We still have bays 5 and 6 to do and they are booked for the week of June 9. Total spend so far is $48,000 against the $75,000 budget. Separately, the parking lot will be restriped on Saturday so please do not park in the east lot that day. Let me know if you have questions.
```

The rewrite:

```example
Warehouse LED swap ahead of plan

Bays 1 to 4 switched to LED fixtures last Thursday, ahead of the plan set in March.

**Why it matters:** The electricians say the new fixtures draw about 40 percent less power.

**By the numbers:**
- **6,200 kWh** at the first meter reading after the swap.
- **10,300 kWh** for the same week last year.
- **$48,000** spent so far of the $75,000 budget.

**What's next:** Bays 5 and 6 are booked for the week of June 9.

**Separate note:** The east parking lot is closed Saturday for restriping, so please park elsewhere.
```

Delivered with `For: the warehouse team, as a project update.` above it and `Cut: the apology for length and the offer to take questions. Nothing of substance.` below it, then the word count.

The same update as a text message, in plain mode (`--plain`), keeping only what fits a phone notification:

```example plain
Warehouse LED swap ahead of plan

Bays 1 to 4 switched to LED fixtures last Thursday, ahead of the plan set in March.

WHY IT MATTERS: The electricians say the new fixtures draw about 40 percent less power.

WHAT'S NEXT: Bays 5 and 6 are booked for the week of June 9.
```

Its cut note names the meter readings, the spend against budget and the parking notice.

## Example: already-short input

The input is already brief and leads with its point, so it gets a light edit: a headline and a tighter sentence, and no labels (GTP-HOUSE-ALREADY-SHORT).

```before
Hey everyone, heads up that the parking lot is getting restriped on Saturday so the east lot will be closed all day, please use the west lot or the street.
```

```example
East lot closed Saturday

The east lot is closed all day Saturday for restriping, so please use the west lot or the street.
```

Delivered with a note that the input was already short, and `Cut: the greeting. Nothing of substance.`
