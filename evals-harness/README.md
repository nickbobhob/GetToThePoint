# Eval harness for get-to-the-point

These scripts run the ten case folders in `get-to-the-point/evals/` with the skill and without it. They sit outside `get-to-the-point/`, so `install.sh` does not ship them. Results go to `get-to-the-point-workspace/iteration-N/` at the repo root, which is gitignored.

The runs are real, billed `claude -p` calls (20 per iteration), so run them only when you mean to.

## Run one iteration

1. Install the current skill: `./install.sh` (the with-skill runs use the installed copy).
2. Launch all 20 runs at once and wait for them:

   ```
   python3 evals-harness/run_iter.py N [SCRATCH_DIR]
   ```

   Each run gets an empty working directory under SCRATCH_DIR (default: `get-to-the-point-evals/` in the system temp folder), outside the repo. With-skill runs use `--allowedTools "Skill(get-to-the-point)"`, and baseline runs use `--disallowedTools "Skill"`. Set `CLAUDE_BIN` to pick the CLI.
3. Post-process: `python3 evals-harness/post.py N`. This writes `outputs/response.md`, `outputs/draft.md`, `timing.json` and `mech.json` per run, and prints one line per run: trigger, checker exit, word counts.
4. Read every `draft.md` against its `response.md` before trusting the checker numbers. The draft extractor follows one fixed rule (see `extract_draft` in post.py), and an unusual reply can fool it.

## Grade

Write a verdict file in the form of `verdicts/iteration-N.json`. It maps case to configuration to `[[passed, evidence], ...]`, in grader order. Mechanical graders come from `mech.json`, and judgment graders follow skill-creator's `agents/grader.md`. Then run:

```
python3 evals-harness/write_grading.py N evals-harness/verdicts/iteration-N.json
```

## Aggregate and view

From the skill-creator folder, with a Python that has PyYAML:

```
python -m scripts.aggregate_benchmark <repo>/get-to-the-point-workspace/iteration-N --skill-name get-to-the-point
python eval-viewer/generate_review.py <repo>/get-to-the-point-workspace/iteration-N --skill-name get-to-the-point \
  --benchmark <repo>/get-to-the-point-workspace/iteration-N/benchmark.json \
  --previous-workspace <repo>/get-to-the-point-workspace/iteration-<N-1> \
  --static <repo>/get-to-the-point-workspace/iteration-N/review.html
```

## Regenerate the case folders

`python3 evals-harness/gen_cases.py` rewrites `get-to-the-point/evals/*/prompt.md`, `case.yaml`, `graders/` and `files/` from the texts in the script. Edit the script, not the case files, if you want the two to stay in step.

The verdict files in `verdicts/` are the grades from the first three iterations, measured before the rename.
