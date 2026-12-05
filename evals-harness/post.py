"""Post-process one iteration: response.md, draft.md, timing.json, trigger check, mechanical facts (mech.json).

Usage: python3 post.py N
"""
import json, os, re, subprocess, sys
N = sys.argv[1]
REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EVALS = f"{REPO}/get-to-the-point/evals"
WS = f"{REPO}/get-to-the-point-workspace/iteration-{N}"
CHECKER = f"{REPO}/get-to-the-point/scripts/check_brevity.py"
FIXED_FMT = {"newsletter-issue": "newsletter", "speech-outline": "speech", "presentation-deck": "presentation"}
PLAIN = {"plain-text-sms"}
COUNT_RE = re.compile(r"^\(?\*?[\d,]+\s+words?\b.*\bmin\b", re.I)
OFFER_RE = re.compile(r"^(want me|would you like|i can also|i can split|happy to|if you'd like|if you want|note:|notes:|a few notes|changes i made|what i changed|let me know if you'd like)", re.I)
PRE_RE = re.compile(r"^(here's|here is|here are|sure|below|okay|ok,)", re.I)

def parse_stream(path):
    ev = {"skill_calls": [], "tools": {}, "result": None, "checker_calls": 0, "checker_exits": []}
    for line in open(path):
        try: e = json.loads(line)
        except Exception: continue
        if e.get("type") == "assistant":
            for c in e["message"]["content"]:
                if c.get("type") == "tool_use":
                    ev["tools"][c["name"]] = ev["tools"].get(c["name"], 0) + 1
                    if c["name"] == "Skill": ev["skill_calls"].append(c["input"].get("skill"))
                    if c["name"] == "Bash" and "check_brevity.py" in c["input"].get("command", ""): ev["checker_calls"] += 1
        if e.get("type") == "result": ev["result"] = e
    return ev

def extract_draft(resp, case):
    text = resp
    if case != "precision-contract-clause":
        blocks = re.findall(r"```[^\n]*\n(.*?)```", resp, re.S)
        blocks = [b for b in blocks if len(b.split()) >= 20]
        if blocks: text = max(blocks, key=len)
    lines = text.splitlines()
    # a "For:" audience line near the top: drop it and anything before it
    for i, l in enumerate(lines[:12]):
        if re.match(r"^\*?\*?for:", l.strip(), re.I): lines = lines[i + 1:]; break
    # preamble --- draft --- notes: keep the largest segment, plus a lone # title just before it
    seps = [i for i, l in enumerate(lines) if l.strip() in ("---", "***", "___")]
    if len(seps) >= 3:
        # separators between slides or items: keep everything from the first to the last separator
        lines = [l for l in lines[seps[0] + 1:seps[-1]] if l.strip() not in ("---", "***", "___")]
    elif seps:
        bounds = [-1] + seps + [len(lines)]
        segs = [lines[bounds[k] + 1:bounds[k + 1]] for k in range(len(bounds) - 1)]
        big = max(range(len(segs)), key=lambda k: len(" ".join(segs[k]).split()))
        chosen = segs[big]
        if big > 0:
            prev = [l for l in segs[big - 1] if l.strip()]
            if prev and prev[0].lstrip().startswith("#"): chosen = [prev[0], ""] + chosen
        lines = chosen
    if case != "precision-contract-clause":
        lines = [re.sub(r"^\s*>\s?", "", l) for l in lines]
    # everything from a "Cut:" line on is the cut note and count line, not draft
    for i, l in enumerate(lines):
        if re.match(r"^\*?\*?cut\b.*:", l.strip(), re.I): lines = lines[:i]; break
    out = [l for l in lines if l.strip() not in ("---", "***", "___")]
    # leading audience line and chat preamble
    while out and not out[0].strip(): out.pop(0)
    while out and (re.match(r"^\*?\*?for:", out[0].strip(), re.I) or (PRE_RE.match(out[0].strip()) and out[0].strip().endswith(":"))):
        out.pop(0)
        while out and not out[0].strip(): out.pop(0)
    # trailing count line and assistant offers
    changed = True
    while changed:
        changed = False
        while out and not out[-1].strip(): out.pop()
        if out and (COUNT_RE.match(out[-1].strip().strip("*_()")) or OFFER_RE.match(out[-1].strip().strip("*_"))):
            out.pop(); changed = True
    return "\n".join(out).strip() + "\n"

def words(s): return len(re.findall(r"\S+", s))

def run_checker(draft, source, fmt, plain):
    cmd = ["python3", CHECKER, "--format", fmt, "--json"] + (["--plain"] if plain else [])
    p = subprocess.run(cmd, input=draft.rstrip("\n") + "\n=== SOURCE ===\n" + source, capture_output=True, text=True)
    try: findings = json.loads(p.stdout)
    except Exception: findings = [{"raw": p.stdout + p.stderr}]
    return p.returncode, findings

def norm(s):
    s = re.sub(r"^\s*>\s?", "", s, flags=re.M)
    s = s.replace("’", "'").replace("“", '"').replace("”", '"')
    return re.sub(r"\s+", " ", s).strip()

summary = []
for case in sorted(os.listdir(WS)):
    if not os.path.isdir(f"{WS}/{case}"): continue
    cd = f"{EVALS}/{case}"
    for config in ("with_skill", "without_skill"):
        rd = f"{WS}/{case}/{config}"
        ev = parse_stream(f"{rd}/stream.jsonl")
        r = ev["result"] or {}
        resp = r.get("result") or ""
        open(f"{rd}/outputs/response.md", "w").write(resp)
        u = r.get("usage") or {}
        tot = sum(u.get(k, 0) or 0 for k in ("input_tokens", "output_tokens", "cache_creation_input_tokens", "cache_read_input_tokens"))
        dur = r.get("duration_ms") or 0
        json.dump({"total_tokens": tot, "duration_ms": dur, "total_duration_seconds": round(dur / 1000, 1),
                   "input_tokens": u.get("input_tokens"), "output_tokens": u.get("output_tokens"),
                   "cache_creation_input_tokens": u.get("cache_creation_input_tokens"), "cache_read_input_tokens": u.get("cache_read_input_tokens"),
                   "num_turns": r.get("num_turns")}, open(f"{rd}/timing.json", "w"), indent=2)
        prompt = open(f"{rd}/prompt.txt").read()
        source = prompt
        if os.path.isdir(f"{cd}/files"):
            for fn in sorted(os.listdir(f"{cd}/files")): source += "\n" + open(f"{cd}/files/{fn}").read()
        draft = extract_draft(resp, case)
        open(f"{rd}/outputs/draft.md", "w").write(draft)
        first = next((l for l in draft.splitlines() if l.strip()), "")
        fmt = FIXED_FMT.get(case) or ("email" if first.lower().lstrip("*").startswith("subject:") else "update")
        rc, findings = run_checker(draft, source, fmt, case in PLAIN)
        head = re.sub(r"^(#+\s*|\*\*|subject:\s*)", "", first.strip(), flags=re.I).strip("* ")
        labels = [l.strip() for l in draft.splitlines() if re.match(r"^\s*(\*\*[^*]+:\*\*|[A-Z][A-Z' ]{2,}:)", l)]
        m = {"case": case, "config": config,
             "is_error": r.get("is_error"), "subtype": r.get("subtype"), "permission_denials": r.get("permission_denials"),
             "skill_calls": ev["skill_calls"], "triggered": "get-to-the-point" in ev["skill_calls"], "tools": ev["tools"],
             "checker_calls_in_run": ev["checker_calls"],
             "format_used": fmt, "plain": case in PLAIN, "checker_exit": rc,
             "errors": [(f.get("rule_id"), f.get("message")) for f in findings if f.get("severity") == "error"],
             "warnings": [(f.get("rule_id"), f.get("message")) for f in findings if f.get("severity") == "warn"],
             "info": [f.get("message") for f in findings if f.get("severity") == "info"],
             "draft_words": words(draft), "headline": head, "headline_words": words(head),
             "has_double_star": "**" in draft, "has_hash": "#" in draft, "labels": labels,
             "h2_count": len(re.findall(r"^#{2,3} ", draft, re.M)),
             "em_en_dash_in_response": ("\u2014" in resp) or ("\u2013" in resp)}
        if case == "precision-contract-clause":
            clause = open(f"{cd}/files/clause.txt").read()
            m["clause_exact"] = norm(clause).strip('"') in norm(resp)
        if case == "already-short-note":
            src = prompt.split("\n\n", 1)[1].strip()
            m["input_words"] = words(src)
            m["limit"] = words(src) + words(head)
        json.dump(m, open(f"{rd}/mech.json", "w"), indent=2)
        summary.append(m)
for m in summary:
    print(f"{m['case']:28} {m['config']:13} trig={m['triggered']!s:5} skills={m['skill_calls']} deny={len(m['permission_denials'] or [])} err={m['is_error']} chk={m['checker_exit']} fmt={m['format_used']} words={m['draft_words']} head={m['headline_words']} **={m['has_double_star']} errs={[e[0] for e in m['errors']]}")
