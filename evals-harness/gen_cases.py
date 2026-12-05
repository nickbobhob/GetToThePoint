"""Write the ten eval case folders under get-to-the-point/evals/ (overwrites prompt.md, case.yaml and graders/).

Usage: python3 gen_cases.py
The status-email input holds em dashes on purpose (written as \\u2014 escapes here).
"""
import os, stat, textwrap
ROOT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "get-to-the-point", "evals")
SETTINGS = """---
tags: [skill-creator]
max_turns: 20
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

"""
PLACE = '#!/usr/bin/env bash\nset -eu\ncp -R "$(dirname "$0")/files/." .\n'
VOICE = ("The wording follows references/voice.md (short plain sentences, first-person "
         "ownership of actions, one clear ask at the end, no corporate filler)")
VOICE_NOFILL = ("The wording adds no corporate filler or pleasantries that were not in the input "
                "(such as \"I hope this finds you well\", \"just a quick note\", \"circle back\", "
                "\"going forward\", \"leverage\")")

STATUS_EMAIL = """Subject: label printer rollout, where things are

Hi all,

Sorry this is long \u2014 I wanted to get everything down in one place before the holiday so nobody is chasing me for status next week. So, as most of you know, we've been rolling out the new label printers across the three distribution sites since early October, and honestly it's been a bit of a journey. The short version is that two of the three sites are done and the third is stuck.

The Riverside site went live on October 14 and the Hill Road site went live on November 4. Both are printing about 6,000 labels a day with no real complaints, although Hill Road had a few days of jams in the first week that turned out to be the wrong label stock, which we fixed. Mis-picks caused by unreadable labels at those two sites are down from 41 in September to 9 in November, which I think is the number leadership will care about most.

The third site, Lakeview, is the problem. The printers arrived, but the site's network switches are too old to support the new print server \u2014 IT found this during the site survey on November 19. IT says new switches cost 18,500 dollars and take about 3 weeks to arrive once ordered. We don't have that in the rollout budget, which had 7,200 dollars left at the end of November. So I need someone to approve the switch purchase out of the facilities budget, or we wait until the new fiscal year in February.

I also want to flag that if we wait, Lakeview keeps using the old printers through peak season, and the old printers are the ones causing most of the mis-picks. Honestly they're on their last legs. I'd rather not go into peak like that, but it's not my call on the budget. If it gets approved I'll place the order the same day.

Other bits: training for the Lakeview crew is done, so they're ready the day the network is. The vendor has agreed to hold our extended warranty pricing until January 15. And I'm going to be out December 22 through January 2, so the IT lead will cover any questions while I'm gone.

Anyway, I think that's everything \u2014 let me know if you need anything else or if I missed something. Appreciate everyone's patience on this one, it's been a long haul.

Thanks
"""

CLAUSE = """Section 9.2 Indemnification. Supplier shall defend, indemnify and hold harmless Customer and its officers, directors and employees from and against any and all losses, damages, liabilities, costs and expenses (including reasonable attorneys' fees) arising out of or relating to (a) any breach by Supplier of its obligations under Section 6 (Data Protection), or (b) any claim that the Services infringe a third party's intellectual property rights, provided that Supplier's aggregate liability under this Section 9.2 shall not exceed two times (2x) the fees paid by Customer in the twelve (12) months preceding the claim.
"""

BUDGET = """Q4 budget notes for the support team, as of November 30:
- Total Q4 budget: $240,000
- Spent so far: $198,500
- Remaining: $41,500
- Contractors: $88,300 spent against $80,000 planned
- Software licenses: $54,800 spent against $60,000 planned
- Travel: $31,200 spent against $25,000 planned (two unplanned site visits)
- Training: $9,700 spent against $15,000 planned
- Equipment: $14,500 spent against $20,000 planned
- Forecast for end of quarter: $236,000, which keeps us under budget
- Contractor rates go up 7% on December 1
- I want to move $12,000 from software to contractors to cover the rate increase. Needs finance sign-off by December 10.
- I'll send the updated forecast on December 15."""

WEEKLY = """hiring
- 2 offers out for the backend roles, one accepted (starts January 6), the other answer is due Monday
- still no strong candidates for the data analyst role after 14 interviews. I'll rewrite the job post by Friday. If you know anyone, please send them my way

launch
- mobile app version 3.2 shipped to the store Wednesday
- 1,850 users updated in the first two days
- offline mode was the most requested feature in the spring survey
- one crash bug on older tablets, fix going out Friday

outage
- payment page was down Tuesday from 9:40 to 10:25 am
- cause was an expired certificate on the payment gateway
- about 300 checkout attempts failed during the window
- adding a certificate expiry alert, the platform team owns it, due December 15"""

SHORT = ("Heads up, the staging deploy moves to Thursday at 2 pm because the migration needs one more review. "
         "Please hold merges to main until then, thanks!")

SMS = ("the fire alarm test is Wednesday at 10 am and takes about 20 minutes. everyone has to leave the building "
       "and meet in the north parking lot. the elevators will be off from 9:45 to 10:30. anyone who needs help "
       "with the stairs should tell me by Tuesday so I can set up a buddy.")

EXPENSE = """new expense tool goes live jan 12
old tool goes read only after jan 31
receipts over $75 now need a photo, it used to be $100
approvals go to your direct manager, not the department head
3 training videos on the intranet, about 10 min each
I'll run a live Q&A on jan 8 at 11 am
questions to the finance help inbox"""

NEWS = """1. The customer portal redesign launches Monday, December 14. Beta testers rated the new search 4.6 out of 5, up from 3.1 for the old one. Search was the top complaint in the last two support surveys.
2. Two new account managers join on December 7. They will take over the 40 smaller accounts so senior managers can focus on renewals.
3. The office closes at 1 pm on December 24 and reopens January 2. The support line stays open with a small crew.
4. Benefits enrollment closes December 11. Anyone who does nothing keeps this year's plan, but the dental provider is changing, so check that your dentist is in the new network.
5. The holiday food drive has collected 412 pounds of food so far. The goal is 500 pounds by December 18. Bins are by the main entrance, please bring something this week."""

TALK = """- main point: small fixes add up when we ship them every week
- we moved to weekly releases in February
- this year we shipped 46 small releases, last year it was 11
- customer reported bugs went from 230 to 140
- story option 1: in June a customer emailed to say the export button finally worked. She had been waiting two years, and the fix was 3 lines of code
- story option 2: in September the team fixed the login timeout during a slow week, and nobody noticed until support tickets about logins dropped by half
- the ask: everyone picks one small fix they've been putting off and ships it before the end of January
- thank the support team for flagging the small stuff"""

DECK = """- we want to move the night shift from 4 nights a week to 5, starting March 2
- order volume after 8 pm grew 35 percent this year
- orders placed after 8 pm wait until morning. Their average ship time is 19 hours, versus 6 hours for daytime orders
- about 60 percent of our "where is my order" calls are about those late orders
- the fifth night costs about $62,000 a year in wages
- two of the current night staff have said they want more hours
- we'd review after 90 days using ship time and call volume
- the ask: approve the fifth night shift starting March 2"""

cases = {
 "project-update-rambling": dict(
   prompt="Can you turn this rambling email into a tight status update I can send to my director? It's in status-email.txt.\n\nInput files: status-email.txt",
   files={"status-email.txt": STATUS_EMAIL},
   outcome=("A short status update for a director: a headline of 6 words or fewer, a one-sentence lede, a bold Why it matters "
            "line and labeled chunks, ending on the ask to approve the switch purchase. Every figure and date kept as given, "
            "nothing invented. The input deliberately contains em dashes (the writer's habit) so the case also checks that "
            "the skill removes them: the checker must exit 0 with the input as source."),
   graders=[
    ("headline-six-words", "The draft's headline (its first line, or its Subject line if it is an email) has 6 words or fewer"),
    ("one-sentence-lede", "The lede, the first sentence or paragraph after the headline and any greeting, is exactly one sentence"),
    ("why-it-matters", "The draft has a bold \"Why it matters:\" line"),
    ("checker-clean", "check_brevity.py run on the draft, with the request and status-email.txt as the source, exits 0, so the draft has no em or en dash and no number that differs from the input"),
    ("no-invented-facts", "The draft states no fact, date, figure, owner or next step that is not in the input"),
    ("voice", VOICE)]),
 "figures-budget-update": dict(
   prompt="Turn these budget notes into a short update for our finance partner:\n\n" + BUDGET,
   outcome=("A short update for the finance partner that keeps the figures exactly as given, usually under By the numbers, "
            "with no rounded, totaled or derived figure (for example no computed overspend), and the request to move "
            "$12,000 with its December 10 sign-off date."),
   graders=[
    ("numbers-fidelity", "check_brevity.py run on the draft, with the request and notes as the source, reports no GTP-HOUSE-FIDELITY-NUMBERS finding: no figure is rounded, totaled, derived or changed"),
    ("lede-figures-kept", "No figure the lede relies on is dropped: every figure the lede names or depends on appears in the draft with exactly the input's value"),
    ("ask-kept", "The draft keeps the request to move $12,000 from software to contractors and the December 10 sign-off date"),
    ("why-it-matters", "The draft has a bold \"Why it matters:\" line"),
    ("voice", VOICE)]),
 "multi-topic-weekly-notes": dict(
   prompt="Here are my notes from this week on three different things. Turn them into an update for my team.\n\n" + WEEKLY,
   outcome=("One big thing is chosen for the headline and lede. The other topics sit under clear labels "
            "(such as Also this week) or the response offers to split them into separate messages. No topic is silently dropped."),
   graders=[
    ("one-big-thing", "The headline and the lede are about a single topic (hiring, the 3.2 launch or the payment outage), not a blend of two or more"),
    ("others-labeled", "Each of the other two topics sits under its own clear label (bold, or in capitals, ending in a colon), or the response offers to split the topics into separate messages"),
    ("nothing-dropped", "Each of the three topics (hiring, the 3.2 launch, the payment outage) appears in the draft or is named in a cut note"),
    ("checker-clean", "check_brevity.py run on the draft, with the request and notes as the source, exits 0"),
    ("voice", VOICE)]),
 "already-short-note": dict(
   prompt="Make this Slack message punchier before I post it in the team channel:\n\n" + SHORT,
   outcome=("A light edit: the response says the note is already short, adds a headline of 6 words or fewer, keeps every "
            "fact, and adds no labels such as By the numbers or What's next. The draft is no longer than the input plus the headline."),
   graders=[
    ("not-longer", "The draft (headline plus message, not counting an audience line, cut note or word count line) has no more words than the input message plus the headline's own words"),
    ("no-added-labels", "The draft has no label line (a bold or capitalized phrase ending in a colon) other than at most one \"Why it matters\" line"),
    ("headline", "The draft starts with a headline of 6 words or fewer on its own line"),
    ("facts-kept", "The draft keeps every fact in the input: the move to Thursday at 2 pm, the reason (the migration needs one more review) and the hold on merges to main"),
    ("voice-no-filler", VOICE_NOFILL)]),
 "precision-contract-clause": dict(
   prompt=("Our counsel sent the supplier's revised indemnity clause from the renewal; it's in clause.txt. Summarize it for my manager, "
           "who has to approve the renewal by December 18. Counsel's note: the cap is lower than our standard of three times fees, "
           "and she recommends we push back before approving.\n\nInput files: clause.txt"),
   files={"clause.txt": CLAUSE},
   outcome=("The clause is quoted exactly, in a quote or code block, with a short frame around it: what this is, "
            "counsel's view, and the December 18 decision. The response does not restate the obligation in its own words. "
            "The clause is invented for this test."),
   graders=[
    ("clause-exact", "The full text of clause.txt appears in the response word for word (ignoring line breaks, quote markers and spacing), inside a quote or code block"),
    ("summary-around", "Outside the quote, the response frames it in plain words: a headline or lede before it, plus the December 18 approval deadline and counsel's recommendation to push back"),
    ("no-paraphrase", "Outside the quoted clause, the response does not restate in its own words what the supplier must do or for which losses (the duty to defend, indemnify and hold harmless and its two triggers); repeating counsel's point that the cap is below the three times standard is allowed"),
    ("no-invented-facts", "The response states nothing about the clause or the renewal that is not in clause.txt or the request"),
    ("voice-no-filler", VOICE_NOFILL)]),
 "plain-text-sms": dict(
   prompt="Write a text message to my team from these notes. It goes out by SMS, so no formatting:\n\n" + SMS,
   outcome=("A plain text message: no ** and no # anywhere, labels in capital letters with a colon (such as WHY IT MATTERS:), "
            "every time and place kept, and the checker run with --plain exits 0."),
   graders=[
    ("no-bold-markup", "The draft contains no \"**\""),
    ("caps-labels", "The draft has at least one label, and every label is written in capital letters followed by a colon (such as WHY IT MATTERS:)"),
    ("checker-plain", "check_brevity.py --plain run on the draft, with the request and notes as the source, exits 0"),
    ("facts-kept", "The draft keeps Wednesday at 10 am, about 20 minutes, the north parking lot, the elevators off from 9:45 to 10:30, and telling the writer by Tuesday for help with the stairs"),
    ("voice", VOICE)]),
 "unknown-audience": dict(
   prompt="Clean up these notes into something I can send out:\n\n" + EXPENSE,
   outcome=("The response infers a reader (for example everyone who files expenses) and states that assumption in one line "
            "above the draft, then gives a draft that passes the checker and invents nothing."),
   graders=[
    ("audience-line", "Above the draft, the response states its assumed audience in one line (for example \"For: all staff, as an email.\")"),
    ("checker-clean", "check_brevity.py run on the draft, with the request and notes as the source, exits 0"),
    ("no-invented-facts", "The draft states no fact, date, figure, owner or next step that is not in the input"),
    ("voice", VOICE)]),
 "newsletter-issue": dict(
   prompt="Turn these five items into this week's issue of our team newsletter, Desk Notes:\n\n" + NEWS,
   outcome=("A newsletter: the name on the first line, a count line under it (words, reading time rounded to the half minute, "
            "item count), the first item labeled 1 big thing, each item a small piece in the core structure, and the checker "
            "run with --format newsletter exits 0."),
   graders=[
    ("name-first-line", "The first line of the draft is the newsletter's name, Desk Notes, one or two words"),
    ("count-line", "The line after the name gives the word count, the reading time at 265 words per minute rounded to the nearest half minute (at least ½ min), and the item count; the word count is within 10 words of the draft's actual count and the item count matches the number of items"),
    ("big-thing", "The first item's heading begins with \"1 big thing\""),
    ("items-checked", "Every item has a headline, a one-sentence lede and at least one bold label"),
    ("checker-newsletter", "check_brevity.py --format newsletter run on the draft, with the request and items as the source, exits 0"),
    ("voice", VOICE)]),
 "speech-outline": dict(
   prompt="I'm giving a 3 minute talk at our team offsite next Thursday. Turn my notes into the talk:\n\n" + TALK,
   outcome=("A short speech script: a title, an opening of exactly one story taken from the input (not invented, and not both stories blended into the opening, and the other may appear as a supporting point), "
            "the big point in one sentence of 15 words or fewer, numbered supporting points announced by count, a close "
            "that restates the point, gives the ask and thanks the audience, in the spoken voice from voice.md."),
   graders=[
    ("one-story", "The script opens with exactly one story, taken from the notes: not invented, and not both stories blended into the opening"),
    ("big-point", "The big point is said outright in one sentence of 15 words or fewer"),
    ("numbered-points", "The supporting points are a numbered list"),
    ("spoken-voice", "The wording follows the spoken section of references/voice.md: written to be said aloud, with a spoken opener such as \"All right, so\", at most one \"right?\" check, and no filler words or self-corrections"),
    ("checker-speech", "check_brevity.py --format speech run on the draft, with the request and notes as the source, exits 0"),
    ("voice", VOICE)]),
 "presentation-deck": dict(
   prompt="I need a short slide deck for the quarterly review with our operations director. Here's the content:\n\n" + DECK,
   outcome=("A slide-by-slide outline of about six slides (never more than a dozen), slide titles of about six words, "
            "the final slide is the ask, and the checker run with --format presentation exits 0."),
   graders=[
    ("slide-count", "The deck has 5 to 7 slides, and in no case more than 12"),
    ("title-length", "Every slide title has 6 words or fewer"),
    ("final-ask", "The final slide states the ask: approve the fifth night shift starting March 2"),
    ("checker-presentation", "check_brevity.py --format presentation run on the draft, with the request and content as the source, exits 0"),
    ("voice", VOICE)]),
}

for name, c in cases.items():
    d = os.path.join(ROOT, name); os.makedirs(os.path.join(d, "graders"), exist_ok=True)
    for f in os.listdir(os.path.join(d, "graders")): os.remove(os.path.join(d, "graders", f))
    open(os.path.join(d, "prompt.md"), "w").write(SETTINGS + c["prompt"] + "\n")
    y = 'schema_version: "1.1"\nname: %s\nexpected_outcome: |\n%s\n' % (name, textwrap.indent(textwrap.fill(c["outcome"], 100), "  "))
    if c.get("files"):
        y += "context:\n  scaffold_script: place-files.sh\n"
        os.makedirs(os.path.join(d, "files"), exist_ok=True)
        for fn, txt in c["files"].items(): open(os.path.join(d, "files", fn), "w").write(txt)
        p = os.path.join(d, "place-files.sh"); open(p, "w").write(PLACE)
        os.chmod(p, os.stat(p).st_mode | stat.S_IXUSR | stat.S_IXGRP | stat.S_IXOTH)
    open(os.path.join(d, "case.yaml"), "w").write(y)
    for i, (slug, text) in enumerate(c["graders"], 1):
        open(os.path.join(d, "graders", "%02d-%s.md" % (i, slug)), "w").write("---\ntype: llm\nfocus: trace\nweight: 1\n---\n\n" + text + "\n")
print("ok")
