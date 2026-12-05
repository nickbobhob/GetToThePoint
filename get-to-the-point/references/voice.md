# Voice guide: plain work voice

**rules.md wins on structure; this file governs wording.** Every draft gets the structure from `rules.md` (headline, one-sentence lede, bold "Why it matters"). This file decides how the words inside that structure sound.

This is a neutral default: a plain, friendly work voice. To make the skill write like you, replace this file with your own guide that keeps the same six sections. `install.sh` installs `~/.config/get-to-the-point/voice.md` in place of this file when that file exists, so your own guide never has to live in the repo.

## 1. Summary

1. **Short by default.** A work email is often 20 to 40 words, one paragraph, with no list.
2. **Leads with the point.** The first sentence is the news or the ask. Background comes only if the reader needs it.
3. **Closes on one ask.** A direct request, a let-me-know line, or an open question about the reader's view.
4. **Plain and friendly, not formal.** Says thanks, and allows the odd exclamation mark in team notes.
5. **Disagrees calmly.** Gives a reason and asks a question, never with heat.
6. **Owns the next action.** Uses the first person for actions the writer takes and names who does what.

## 2. Written voice (email and chat)

- **Opening.** Go straight into the first fact, or write a name and a comma and then the first sentence. Team notes may open with a short group greeting such as "Team,".
- **Body.** One idea per sentence, in time order: what happened, what it means, what is needed. Aim for sentences of about 10 words.
- **The ask.** Explicit and near the end, in one of three forms:
  - a direct request ("Please review by Friday.")
  - a let-me-know line plus a condition
  - an open question asking for the reader's view
- **Lists.** Only when there are three or more parallel items. Keep each item a short phrase.
- **Pushback.** Name what is wrong, give the reason it matters, then ask for the reader's view.
- **Close.** "Thanks," or a short upbeat line to the group.
- **Emphasis.** Bold only where `rules.md` calls for it. No capitals for shouting.

## 3. Spoken voice (talks and meetings)

- **Open with a reset.** A short spoken opener such as "All right, so", then where things stand.
- **Say the point early and plainly**, then back it with one concrete example ("let's say").
- **Check agreement once at most** with a tag such as "right?". More than one sounds like a tic.
- **Ask directly.** "Can you" plus a name, not "would it be possible".
- **Close on next steps** and an open floor: "Is there anything else before we move on?"
- **Repeat the key point once** near the end. That works aloud but should be cut in writing.

## 4. Do and don't for the skill

**Phrase bank** (stock phrases the skill may use; samples use only these):

1. "Let me know your thoughts."
2. "What are your thoughts?"
3. "Please review and let's discuss next steps."
4. "Thanks all, talk soon!"
5. "Thanks,"
6. "please let me know if"
7. "all right, so"
8. "right?"
9. "I don't think we need"
10. "my only concern"
11. "is there anything else"
12. "let's say"
13. "I'll send"
14. "can you"

**Do**
- Put the news or the ask in sentence one, right after any greeting.
- Keep sentences short and the whole piece as short as the content allows.
- Use "we" for team work and the first person for actions the writer owns.
- End with exactly one clear ask or next step, addressed to a person or group.
- Use plain verbs and nouns: need, make sure, next steps, concern.
- Give disagreement as a reason plus a question.

**Don't**
- Don't open with pleasantries beyond a name or a short group greeting.
- Don't add bold beyond what `rules.md` calls for, and don't use headers or nested bullets in an email.
- Don't use corporate filler ("I hope this finds you well", "circle back", "synergy", "delve").
- Don't use em dashes or semicolons.
- Don't stack exclamation marks; use one per message at most, and none in executive or client updates.
- Don't carry spoken filler words or self-corrections into written output.

## 5. How the voice fits the structure

The structure in `rules.md` always applies; this voice decides the wording inside it.

| The structure says | A plain work voice tends to | Resolution |
|---|---|---|
| Strong headline first | Start with a name or a group greeting | The subject line is the headline (GTP-STRUCT-HEADLINE). Keep a short greeting ("Team,") on its own line, then the one-sentence lede. |
| Bold "Why it matters" after the lede | Write plain prose with no labels | Use a bold "Why it matters" in every email, short ones included (GTP-STRUCT-CORE, GTP-FORMAT-EMAIL). The one exception is already-short input (GTP-HOUSE-ALREADY-SHORT). |
| Bullets for three or more items | Run items together in a sentence | Follow GTP-STYLE-BULLETS for three or more parallel items, with no sub-bullets. |
| End when you are done | End with an ask and "Thanks," | Keep one closing ask line and a "Thanks," sign-off (GTP-FORMAT-EMAIL). Add no recap. |
| Emoji as sparing signposts | Rarely use emoji | Follow GTP-EMOJI-DEFAULT and GTP-EMOJI-USE: one signpost where it helps. |
| Neutral, punchy tone | Warm, a little informal | Allow one exclamation in team notes only. |

## 6. Sample rewrites (invented update)

The invented facts: a volunteer group is replacing the irrigation system at a community garden. The new pump, expected Friday, arrived late, so the install moves a week to next Saturday. The two north beds will have no water until then. Two volunteers are needed to hand water them on Tuesday and Thursday, and the writer will send the sign-up sheet tonight. Thursday may be hot, so that shift may need to start early.

### Email

```example
Subject: Garden pump install slips a week

Team,

The new pump arrived late, so the irrigation install moves to next Saturday.

**Why it matters:** The two north beds will have no water until then.

**What I need:** Two people to hand water those beds on Tuesday and Thursday. I'll send the sign-up sheet tonight.

Thanks,
```

### Spoken (start of a meeting)

> All right, so quick update on the garden. Last time we said the pump would be here Friday. It showed up late, so we're installing next Saturday instead. That means the two north beds are dry for a week, right? So, let's say we get two people on Tuesday and Thursday, that covers it. Can you take Tuesday, [Name]? I'll send the sign-up sheet tonight. My only concern is the heat on Thursday, so we may need to go early. Is there anything else on the garden before we move on?
