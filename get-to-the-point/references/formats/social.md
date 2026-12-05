# Format: social

Main rules: GTP-FORMAT-SOCIAL and GTP-FORMAT-SOCIAL-PLATFORM. Checker: `--format social`.

## When to use it

A post for a social platform, such as a professional network, a text-first feed or an image-first app.

## Structure, in order

A social post has no headline, lede or "Why it matters" block (GTP-STRUCT-CORE). It carries one thing.

1. **The one thing.** One fresh fact, one number worth remembering or one surprising quote, said in the first line. One emoji may lead it as a signpost (GTP-EMOJI-USE).
2. **Support**, as short stacked lines, one figure or point per line.
3. **Close** with the value, a thank-you or a pointer to fuller material the input names. Give value first and do not lead with a request to click or buy.

## Fit the platform (GTP-FORMAT-SOCIAL-PLATFORM)

- **Text-first, fast platforms:** facts, data, quotes and breaking news.
- **Image-first platforms:** suggest one clean, simple image and keep the text very short.
- **Feed platforms:** a provocative but accurate angle. Never stretch a fact to get there (GTP-HOUSE-FIDELITY-FACTS).

## Length

- As short as the one thing allows.
- Sentences of 20 words or fewer.
- No hashtags or handles unless the input or the user supplies them.

## Example

The input, a draft announcement:

```before
We are excited to share that after many months of hard work, our recycling program across our 3 offices has reached a big milestone. In 2025 we diverted 41 tons of waste from landfill, up from 17 tons in 2024. The biggest single change was replacing disposable cups in the cafes, which alone accounted for 9 tons. We want to thank every employee who took part. Read the full report on our website.
```

The rewrite:

```example
♻️ Our 3 offices kept 41 tons of waste out of landfill in 2025.

Up from 17 tons in 2024.
Biggest single change: replacing disposable cafe cups, 9 tons on its own.

Thanks to everyone who took part. Full report on our website.
```

Delivered with `For: followers on a professional network, as a text post.` above it and `Cut: the "many months of hard work" framing. Nothing of substance.` below it.
