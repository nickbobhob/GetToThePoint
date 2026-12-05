# GetToThePoint

A Claude skill, `get-to-the-point`, that rewrites rough notes, long drafts, transcripts, updates and emails into short, scannable pieces people actually read. Output is a short headline, a one-sentence lede, a bold "Why it matters" line and labeled bullets. It keeps every number and fact, runs a checker script, and says what was cut. It covers work updates, emails, newsletters, meeting agendas and notes, social posts, speeches and presentation outlines.

The rules live in `get-to-the-point/references/rules.md`. Each rule has its own ID (for example `GTP-STRUCT-LEDE`), says why it exists, and says whether the checker or the writer enforces it.

## Install

```
./install.sh
```

This copies `get-to-the-point/` to `~/.claude/skills/get-to-the-point/` and, when Anthropic's skill-creator skill is installed, validates the copy and builds `dist/get-to-the-point.skill` for claude.ai. Validation and packaging need a Python with PyYAML (the script finds one itself, or set `SKILL_PYTHON`). Set `SKILL_CREATOR` to the skill-creator folder if the script cannot find it.

## Make It Sound Like You

`get-to-the-point/references/voice.md` is a neutral, plain work voice. To use your own, write a guide with the same six sections and save it as `~/.config/get-to-the-point/voice.md` (or point `GTTP_VOICE` at it). `install.sh` installs it in place of the default, so your personal guide never has to live in the repo.

## Use It in Claude Code

The skill starts on its own when a request fits. Example phrases:

- "Get to the point: rewrite this update."
- "Make this punchier."
- "Tighten this email, it's going to 40 people."
- "Turn these notes into a short update for my boss."
- "Turn this transcript into meeting notes: decisions, owners, dates."
- "Draft a skimmable agenda for tomorrow's budget review."
- "Boil these notes down to a 5 minute talk outline."

Headless runs (`claude -p`) need the skill allowed so it can start:

```
claude -p "Tighten this update: ..." --allowedTools "Skill(get-to-the-point)"
```

## Use It in claude.ai

1. Run `./install.sh` to build `dist/get-to-the-point.skill`.
2. In claude.ai open Settings, Capabilities, Skills, and upload `dist/get-to-the-point.skill`.
3. The checker is a Python script, so it needs code execution. Where it cannot run, the skill checks its own draft against the rules instead.

## Run the Tests

```
python3 -m unittest discover -s tests -v
```

The checker uses only the Python standard library and runs on Python 3.9 or later.

The checker's number test is set membership: it flags a number that is not in the input, but not a number moved from one fact to another. The skill's final read against the input covers the rest.

## Evals

The output-quality evals (with the skill and without it) are in `evals-harness/`. See `evals-harness/README.md`. They are real, billed `claude -p` runs.

Last measured result: **52 of 52 graders passed with the skill, 24 of 52 without it** across 10 cases, one run per case. The verdicts are in `evals-harness/verdicts/iteration-3.json`. That run was measured before the rename and before the last wording changes, and has not been repeated since.

## Description Tuning

The description decides when the skill starts. It was tuned with skill-creator's `run_loop.py` against 20 synthetic trigger queries (10 should trigger, 10 should not), split 12 train and 8 held-out test, 2 runs per query. The tuned description scored 23 of 24 runs on train and 16 of 16 on test, against 21 of 24 and 16 of 16 for the first draft. It has been reworded since (the rename and the removal of outside names), and the new wording has not been re-scored. The queries are in `evals-harness/trigger-queries.json`.

Run `run_eval.py` with `--num-workers 1`. With parallel workers, several identical temporary copies of the skill are listed at once and trigger detection misses most runs.

## License

MIT. See `LICENSE`.

This is an independent project. It is not affiliated with or endorsed by any publisher or media company.
