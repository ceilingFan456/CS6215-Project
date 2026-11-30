"""Phase B: generate one CSS-2.1-whitelisted page per reference screenshot and preflight it (P8).

Preflight = (a) CSS whitelist scan, (b) Firefox capture at 1280px, (c) Cassius `accept`
(the formal model must reproduce Firefox's rendering). On failure the error is fed back to the
LLM; at most 3 attempts. Per-attempt outcomes are logged to results/preflight.json.

usage: python method/generate.py PAGE_ID [PAGE_ID ...]     (PAGE_ID = p<d2c_id>_v<k>)
"""
import json, os, sys, shutil
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from method.llm_client import chat, image, text, extract_block, STATS
from baseline import cassius

ROOT = cassius.ROOT
PROMPT = open(os.path.join(ROOT, "prompts", "generate.md")).read()
FEEDBACK = """The page you produced failed the verifier preflight:

{errors}

Fix these problems while keeping the same design, ids and constraints. Return the complete corrected HTML in one ```html fenced block."""
MAX_ATTEMPTS = 3


def page_dir(pid):
    d = os.path.join(ROOT, "data", "pages", pid)
    os.makedirs(d, exist_ok=True)
    return d


def run_page(pid):
    d2c, variant = pid[1:].split("_v")
    ref = os.path.join(ROOT, "data", "reference", f"{d2c}.png")
    d = page_dir(pid)
    if os.path.exists(os.path.join(d, "preflight.json")):  # resumable
        return json.load(open(os.path.join(d, "preflight.json")))
    prompt = PROMPT if variant == "1" else PROMPT + f"\n(Independent implementation variant {variant}.)\n"
    messages = [{"role": "user", "content": [text(prompt), image(ref)]}]
    log = []
    for attempt in range(1, MAX_ATTEMPTS + 1):
        r = chat(messages, tag=f"generate:{pid}:{attempt}", role="generate")
        html = extract_block(r["text"], "html")
        name = pid
        att_html = os.path.join(d, f"attempt{attempt}.html")
        open(att_html, "w").write(html)
        rec = {"page": pid, "attempt": attempt, "tokens": r["usage"]}
        errors = cassius.css_scan(html)
        if errors:
            rec.update(stage="css_scan", ok=False, errors=errors)
        else:
            # capture under the canonical file name so the Cassius problem is called p<ID>
            canon = os.path.join(d, f"{name}.html")
            shutil.copy(att_html, canon)
            rkt = os.path.join(d, f"{name}.rkt")
            ok, out, secs = cassius.capture(canon, rkt)
            if not ok:
                rec.update(stage="capture", ok=False, errors=[out[-1500:]])
            else:
                ok, out, secs = cassius.accept(rkt, name)
                rec.update(stage="accept", ok=ok, accept_seconds=round(secs, 1))
                if not ok:
                    lines = [l for l in out.splitlines() if l.strip()]
                    rec["errors"] = ["\n".join(lines[-40:])]
        log.append(rec)
        print(json.dumps({k: v for k, v in rec.items() if k != "errors"}), flush=True)
        if rec["ok"]:
            shutil.copy(att_html, os.path.join(d, "page.html"))
            break
        err_txt = "\n\n".join(e[:2500] for e in rec["errors"])
        if rec["stage"] == "accept":
            err_txt = ("The formal CSS model rejected the page: its rendering differs from Firefox's, usually "
                       "because of an unsupported CSS feature. Simplify the CSS of the elements involved. "
                       "Verifier output (tail):\n" + err_txt)
        messages = messages + [{"role": "assistant", "content": r["text"]},
                               {"role": "user", "content": FEEDBACK.format(errors=err_txt)}]
    json.dump(log, open(os.path.join(d, "preflight.json"), "w"), indent=1)
    return log


if __name__ == "__main__":
    pids = sys.argv[1:]
    with ThreadPoolExecutor(max_workers=8) as ex:
        logs = list(ex.map(run_page, pids))
    print("LLM stats:", STATS)
