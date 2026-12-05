"""Launch all 20 runs (10 cases x with/without skill) of one iteration at once.

Usage: python3 run_iter.py N [SCRATCH_DIR]
Each run gets its own empty working directory under SCRATCH_DIR (default: a folder in the
system temp dir), outside the repo so project files cannot steer it. Set CLAUDE_BIN to
choose the Claude CLI (default: claude on PATH, then ~/.local/bin/claude).
"""
import json, os, re, subprocess, sys, shutil, tempfile, time
N = sys.argv[1]
REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EVALS = f"{REPO}/get-to-the-point/evals"
WS = f"{REPO}/get-to-the-point-workspace/iteration-{N}"
SCR = os.path.join(sys.argv[2] if len(sys.argv) > 2 else os.path.join(tempfile.gettempdir(), "get-to-the-point-evals"), f"iter{N}")
CLAUDE = os.environ.get("CLAUDE_BIN") or shutil.which("claude") or os.path.expanduser("~/.local/bin/claude")
procs = []
for case in sorted(os.listdir(EVALS)):
    cd = f"{EVALS}/{case}"
    if not os.path.isdir(cd): continue
    raw = open(f"{cd}/prompt.md").read()
    prompt = raw.split("---", 2)[2].strip() + "\n"
    graders = [open(f"{cd}/graders/{g}").read().split("---", 2)[2].strip() for g in sorted(os.listdir(f"{cd}/graders"))]
    os.makedirs(f"{WS}/{case}", exist_ok=True)
    json.dump({"eval_name": case, "prompt": prompt.strip(), "assertions": graders}, open(f"{WS}/{case}/eval_metadata.json", "w"), indent=2)
    for config, flags in (("with_skill", ["--allowedTools", "Skill(get-to-the-point)"]), ("without_skill", ["--disallowedTools", "Skill"])):
        rd = f"{WS}/{case}/{config}"; os.makedirs(f"{rd}/outputs", exist_ok=True)
        cwd = f"{SCR}/{case}/{config}"
        if os.path.exists(cwd): shutil.rmtree(cwd)
        os.makedirs(cwd)
        if os.path.exists(f"{cd}/place-files.sh"):
            subprocess.run([f"{cd}/place-files.sh"], cwd=cwd, check=True)
        open(f"{rd}/prompt.txt", "w").write(prompt)
        cmd = [CLAUDE, "-p", "--model", "claude-opus-5-5", "--output-format", "stream-json", "--verbose", *flags]
        p = subprocess.Popen(cmd, cwd=cwd, stdin=open(f"{rd}/prompt.txt"), stdout=open(f"{rd}/stream.jsonl", "w"), stderr=open(f"{rd}/stderr.txt", "w"))
        procs.append((case, config, p, time.time()))
for case, config, p, t0 in procs:
    rc = p.wait()
    print(f"{case} {config} exit={rc}", flush=True)
print("ALL DONE")
