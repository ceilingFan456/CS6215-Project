"""M3 — vision-only judge: the same vision LLM as M4 sees the reference and renderings of the generated page at
320/768/1280/1920 px (plus the same DOM summary as M4, so it can name elements) and lists violated relations.
No solver. Output: results/M3/<page_id>/{bugs.json, cost.json, trace.json}.

    python method/m3/run_m3.py --split dev|test|all [--pages ...]
"""
import argparse, json, os, sys
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.join(ROOT, "scripts"))
from method.llm_client import chat, text, image, extract_json
from method import vizassert_compile as vc
from method.m4.run_m4 import dom_summary, ref_png
from baseline.runner import split_pages

PROMPT = open(os.path.join(ROOT, "prompts", "m3_judge.md")).read()
# Post-hoc fairness control (D21): M3 + the coverage checklist that M4's synthesis prompt contains.
PROMPT_C = open(os.path.join(ROOT, "prompts", "m3c_judge_checklist.md")).read()
METHOD = "M3"
WIDTHS = [320, 768, 1280, 1920]
MAX_RETRIES = 2


def run_page(pid):
    d = os.path.join(ROOT, "results", METHOD, pid)
    prompt = PROMPT_C if METHOD == "M3c" else PROMPT
    os.makedirs(d, exist_ok=True)
    rd = os.path.join(ROOT, "data", "renders", pid)
    if not all(os.path.exists(os.path.join(rd, f"w{w}.png")) for w in WIDTHS):
        import render
        render.render_m3(pid)
    dom_txt, ids, _ = dom_summary(pid)
    msgs = [{"role": "user", "content": [text(prompt.replace("{dom}", dom_txt)), image(ref_png(pid))] +
             [image(os.path.join(rd, f"w{w}.png")) for w in WIDTHS]}]
    usage, trace = [], {"page_id": pid, "attempts": []}
    for attempt in range(MAX_RETRIES + 1):
        r = chat(msgs, tag=f"{METHOD.lower()}:{pid}:{attempt}", role="m4")  # same model/settings as M4 (role 'm4')
        usage.append(r["usage"])
        problems, bugs = [], []
        try:
            raw = extract_json(r["text"])
            if isinstance(raw, dict):
                raw = raw.get("bugs", [])
            for k, x in enumerate(raw):
                p = vc.validate(x, ids)
                ws = x.get("widths")
                if not (isinstance(ws, list) and len(ws) == 2 and all(isinstance(v, (int, float)) for v in ws)):
                    p.append("widths must be [lo, hi] numbers")
                if p:
                    problems.append(f"item #{k} {json.dumps(x)[:160]}: {'; '.join(p)}")
                else:
                    bugs.append(x)
        except Exception as e:
            problems.append(f"could not parse a JSON list: {e}")
        trace["attempts"].append({"attempt": attempt, "cache_key": r["key"], "n_valid": len(bugs), "problems": problems})
        if not problems:
            break
        msgs = msgs + [{"role": "assistant", "content": r["text"]},
                       {"role": "user", "content": "Some items are invalid:\n" + "\n".join(problems) +
                        "\nReturn the complete corrected list in one ```json block."}]
    seen, out = set(), []
    for x in bugs:
        k = vc.canonical(x)
        if k in seen:
            continue
        seen.add(k)
        lo, hi = sorted(float(v) for v in x["widths"])
        out.append({"page_id": pid, "type": x["type"], "elements": x["elements"], "widths": [lo, hi], "method": METHOD,
                    "evidence": x.get("explanation", ""), "assertion_id": None})
    json.dump(out, open(os.path.join(d, "bugs.json"), "w"), indent=1)
    json.dump(trace, open(os.path.join(d, "trace.json"), "w"), indent=1)
    secs = sum(u.get("seconds", 0) for u in usage)
    json.dump({"method": METHOD, "page_id": pid, "wall_seconds": round(secs, 1), "solver_calls": 0, "solver_seconds": 0,
               "llm_calls": len(usage), "llm_seconds": round(secs, 1),
               "input_tokens": sum(u["input_tokens"] for u in usage),
               "output_tokens": sum(u["output_tokens"] for u in usage), "extra": {"reported": len(out)}},
              open(os.path.join(d, "cost.json"), "w"), indent=1)
    print(f"{METHOD} {pid}: {len(out)} bugs reported", flush=True)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--split", default="dev")
    ap.add_argument("--pages", nargs="*")
    ap.add_argument("--checklist", action="store_true", help="post-hoc control M3c (results/M3c)")
    a = ap.parse_args()
    if a.checklist:
        METHOD = "M3c"
    pages = a.pages or split_pages(a.split)
    with ThreadPoolExecutor(max_workers=8) as ex:
        list(ex.map(run_page, pages))
