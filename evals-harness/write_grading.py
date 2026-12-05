"""Write grading.json for every run of one iteration from a verdict file.

Usage: python3 write_grading.py N verdicts/iteration-N.json
The verdict file maps case -> configuration -> [[passed, evidence], ...] in grader order.
"""
import json, sys, os
N, verdict_file = sys.argv[1], sys.argv[2]
REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WS = f"{REPO}/get-to-the-point-workspace/iteration-{N}"
V = json.load(open(verdict_file))
tot = {}
for case, cfgs in V.items():
    texts = json.load(open(f"{WS}/{case}/eval_metadata.json"))["assertions"]
    for config, vs in cfgs.items():
        assert len(vs) == len(texts), (case, config, len(vs), len(texts))
        rd = f"{WS}/{case}/{config}"
        mech = json.load(open(f"{rd}/mech.json")); tim = json.load(open(f"{rd}/timing.json"))
        exps = [{"text": t, "passed": bool(p), "evidence": e} for t, (p, e) in zip(texts, vs)]
        np_ = sum(x["passed"] for x in exps)
        g = {"expectations": exps,
             "summary": {"passed": np_, "failed": len(exps) - np_, "total": len(exps), "pass_rate": round(np_ / len(exps), 2)},
             "execution_metrics": {"tool_calls": mech["tools"], "total_tool_calls": sum(mech["tools"].values()), "errors_encountered": len(mech["permission_denials"] or []),
                                   "output_chars": len(open(f"{rd}/outputs/response.md").read())},
             "timing": {"total_duration_seconds": tim["total_duration_seconds"]},
             "trigger": {"skill_calls": mech["skill_calls"], "skill_triggered": mech["triggered"], "permission_denials": len(mech["permission_denials"] or [])}}
        json.dump(g, open(f"{rd}/grading.json", "w"), indent=2, ensure_ascii=False)
        tot.setdefault(config, [0, 0]); tot[config][0] += np_; tot[config][1] += len(exps)
        print(f"{case:28} {config:13} {np_}/{len(exps)}")
print(tot)
