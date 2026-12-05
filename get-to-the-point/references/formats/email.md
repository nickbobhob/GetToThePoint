# Format: email

Main rules: GTP-FORMAT-EMAIL and GTP-FORMAT-EMAIL-ACTION. Checker: `--format email`.

## When to use it

Any message that goes out as an email, from a two-line reply to a long note to a team or client.

## Structure, in order

1. **Subject line.** Written `Subject: ...`. It is the headline, so at most 6 words: short, direct and urgent (GTP-STRUCT-HEADLINE). One emoji may lead it when it helps the message stand out (GTP-EMOJI-USE).
2. **Greeting.** A short salutation on its own line, such as `Team,` or a name and a comma (voice.md, section 5).
3. **Lede.** One sentence with the news or the ask (GTP-STRUCT-LEDE, GTP-STRUCT-LEDE-NO-WINDUP). Leave a blank line after it.
4. **Why it matters.** A bold label and one sentence, even in a short email (GTP-FORMAT-EMAIL). The one exception is already-short input (GTP-HOUSE-ALREADY-SHORT).
5. **The action**, when the reader must do something: its own bold label near the top, with the steps as a numbered list. Name owners and deadlines only as the input states them (GTP-FORMAT-EMAIL-ACTION).
6. **Supporting data** in bullets or under **By the numbers:**, with key names and figures in bold.
7. **One closing ask** in the user's words, such as "Let me know your thoughts." or "please let me know if" plus a condition (voice.md, section 4).
8. **Sign-off.** `Thanks,` on its own line. Leave the signature block to the mail client.

## Length

- Short. Good work emails often run about 20 words, so keep only what the reader needs to act.
- Sentences of 20 words or fewer, and paragraphs of 3 sentences or fewer.
- No headers and no nested bullets in an email.

**Tone.** Use "please" with clients, and no exclamation marks in executive or client mail.

**Plain-text email.** Use capital-letter labels and run the checker with `--plain`.

## Example

The input, a long email that buries the ask:

```before
Hi everyone, I hope you all had a nice weekend. I wanted to follow up on the note from finance last week about the expense system. As some of you know, we are moving from the old expense tool to the new one at the start of next month, and finance has asked that everyone submit any open reports in the old tool before it is switched off on the 28th. Anything not submitted by then will have to be re-entered by hand in the new tool, which finance says takes about 3 times as long. Right now there are 14 open reports across the team, totaling $9,400. To submit, open the old tool, go to My Reports, select each open report and click Submit. If you have receipts you have not scanned yet, scan them first. Please let me know if you run into any problems.
```

The rewrite:

```example
Subject: Submit open expenses by the 28th

Team,

Please submit every open expense report in the old tool before it shuts off on the 28th.

**Why it matters:** Anything left after that must be re-entered by hand, which finance says takes about 3 times as long.

**What to do:**
1. Scan any receipts you have not scanned yet.
2. Open the old tool and go to My Reports.
3. Select each open report and click Submit.

**By the numbers:** The team has **14 open reports** worth **$9,400**.

Please let me know if you run into any problems.

Thanks,
```

Delivered with `For: the team, as an email.` above it and `Cut: the weekend pleasantry and the reminder that the move happens next month. Nothing the reader needs to act on.` below it, then the word count.
