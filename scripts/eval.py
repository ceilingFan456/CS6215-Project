#!/usr/bin/env python3
"""Evaluation of all bug-finding methods against the oracle ground truth (configs/interfaces.md §7-§9).

    env/venv/bin/python scripts/eval.py [--split test|dev|all] [--root DIR] [--results results]
                                        [--gt data/ground_truth] [--oracle data/oracle] [--tables DIR]

Paths are relative to --root (default: the repository root; the fake fixture lives in tests/eval/fake).
Reads   configs/split.json (falls back to every page that has a ground-truth file),
        <gt>/<page_id>.json, <oracle>/<page_id>.json,
        <results>/<M>/<page_id>/{bugs.json,cost.json,trace.json} for M in M1 M2 M3 M4 M4nr (missing methods skipped).
Writes  <tables>/{main,per_type,cost,m4,width}.{md,tex} and <tables>/metrics.json (every number).
        Default <tables> = <root>/results/tables for --split test, <root>/results/tables/<split> otherwise.

Matching rule (interfaces §8), implemented in `match_page`:
  * canonical key = (page_id, type, elements) with elements sorted for non_overlap / same_row / equal_width;
  * a report matches a GT bug iff same key and the report's width interval intersects one of the GT
    intervals after widening BOTH by ±16 px (i.e. the gap between them is at most 32 px);
  * each GT bug is matched at most once (pass 1, reports in file order);
  * remaining reports whose key equals the key of an already-matched report are "dup" (neither TP nor FP),
    all other remaining reports are FP (pass 2; two passes make the result independent of report order).
  Precision = TP / (TP + FP) (= reports minus duplicates); `precision_raw` = TP / #reports is also stored.
  Oracle-confirmed precision = (#non-duplicate reports whose relation the oracle shows violated somewhere in the
  type's width range) / (TP + FP). Reports naming unknown elements / types count as not confirmed.
"""
import argparse, importlib.util, json, math, os, statistics, sys

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
METHODS = ["M1", "M2", "M3", "M4", "M4nr", "M3c", "M4s4"]
TYPES = ["non_overlap", "contained", "in_viewport", "above", "left_of", "same_row", "equal_width"]
UNORDERED = {"non_overlap", "same_row", "equal_width"}
ARITY = {t: (1 if t == "in_viewport" else 2) for t in TYPES}
FULL, DESKTOP = (320, 1920), (1024, 1920)
RANGE = {t: (DESKTOP if t in ("left_of", "same_row", "equal_width") else FULL) for t in TYPES}
TOL = 1.0
WIDEN = 16             # §8: ± 16 px on both intervals
STEP = 8               # oracle sampling step (§5)
SAMPLED = (320, 768, 1280, 1920)   # the widths M3 looks at (RQ3)
SAMPLE_TOL = 8         # a GT interval "shows at" a sampled width w if it intersects [w-8, w+8]
NARROW_SPAN = 64       # RQ3: narrow-range bug = total violating span <= 64 px or invisible at all sampled widths


def log(*a):
    print(*a, file=sys.stderr)


# ----------------------------------------------------------------------------- oracle check (§3)
class _FallbackOracleError(Exception):
    pass


def _fb_holds(t, bs, vw):
    if t == "non_overlap":
        (la, ta, ra, ba), (lb, tb, rb, bb) = bs
        return ra <= lb + TOL or rb <= la + TOL or ba <= tb + TOL or bb <= ta + TOL
    if t == "contained":
        (la, ta, ra, ba), (lp, tp, rp, bp) = bs
        return la >= lp - TOL and ta >= tp - TOL and ra <= rp + TOL and ba <= bp + TOL
    if t == "in_viewport":
        (la, _, ra, _), = bs
        return la >= -TOL and ra <= vw + TOL
    if t == "above":
        return bs[0][3] <= bs[1][1] + TOL
    if t == "left_of":
        return bs[0][2] <= bs[1][0] + TOL
    if t == "same_row":
        (la, ta, ra, ba), (lb, tb, rb, bb) = bs
        return ta < bb - TOL and tb < ba - TOL
    if t == "equal_width":
        (la, _, ra, _), (lb, _, rb, _) = bs
        return abs((ra - la) - (rb - lb)) <= TOL
    raise _FallbackOracleError("unknown relation type %r" % t)


def fallback_check(rel, oracle):
    """Same semantics as scripts/oracle_check.py::check (used only if that module cannot be imported)."""
    t, els = rel.get("type"), list(rel.get("elements") or [])
    if t not in ARITY or len(els) != ARITY[t]:
        raise _FallbackOracleError("bad relation %r %r" % (t, els))
    missing = [e for e in els if e not in oracle["boxes"]]
    if missing:
        raise _FallbackOracleError("unknown element(s) %s" % missing)
    lo, hi = RANGE[t]
    ws = sorted(oracle["widths"])
    idx = {w: i for i, w in enumerate(ws)}
    out = []
    for w in ws:
        if w < lo or w > hi:
            continue
        bs = [oracle["boxes"][e].get(str(w)) for e in els]
        if any(b is None for b in bs) or _fb_holds(t, bs, oracle["vw"][str(w)]):
            continue
        if out and idx[w] == idx[out[-1][1]] + 1:
            out[-1][1] = w
        else:
            out.append([w, w])
    return out


def _load_oracle_check():
    p = os.path.join(REPO, "scripts", "oracle_check.py")
    try:
        spec = importlib.util.spec_from_file_location("oracle_check", p)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        return mod.check, (getattr(mod, "OracleError", Exception), KeyError, ValueError, TypeError), "scripts/oracle_check.py"
    except Exception as e:  # noqa: BLE001 - fall back to the local copy of the §3 semantics
        log("[eval] cannot import scripts/oracle_check.py (%s: %s); using local fallback" % (type(e).__name__, e))
        return fallback_check, (_FallbackOracleError, KeyError, ValueError, TypeError), "fallback"


ORACLE_CHECK, ORACLE_ERRORS, ORACLE_CHECK_SRC = _load_oracle_check()


# ----------------------------------------------------------------------------- matching (§8)
def canonical(rel, page_id=None):
    t = rel.get("type")
    els = list(rel.get("elements") or [])
    if t in UNORDERED:
        els = sorted(els)
    return (rel.get("page_id") or page_id, t, tuple(els))


def intervals(widths, rtype=None):
    """Normalise a `widths` field: [lo, hi] (report) or [[lo, hi], ...] (GT) -> [[lo, hi], ...].
    Missing widths -> the type's full range (and the caller counts a warning)."""
    if widths is None or widths == []:
        lo, hi = RANGE.get(rtype, FULL)
        return [[lo, hi]]
    if isinstance(widths[0], (int, float)):
        if len(widths) == 1:
            return [[float(widths[0]), float(widths[0])]]
        return [[float(min(widths[0], widths[1])), float(max(widths[0], widths[1]))]]
    return [[float(min(a, b)), float(max(a, b))] for a, b in widths]


def widened_overlap(a, b, widen=WIDEN):
    """Do intervals a=[lo,hi] and b=[lo,hi] intersect after widening both by ±widen?"""
    return a[0] - widen <= b[1] + widen and b[0] - widen <= a[1] + widen


def report_matches(report, gt, page_id=None):
    if canonical(report, page_id) != canonical(gt, page_id):
        return False
    ri = intervals(report.get("widths"), report.get("type"))
    gi = intervals(gt.get("widths"), gt.get("type"))
    return any(widened_overlap(r, g) for r in ri for g in gi)


def match_page(gt_bugs, reports, page_id=None):
    """Returns dict(tp, fp, fn, dup, status=[per report 'TP'|'FP'|'dup'], gt_match=[report index or None])."""
    gt_match = [None] * len(gt_bugs)
    status = [None] * len(reports)
    for i, r in enumerate(reports):                       # pass 1: true positives
        for j, g in enumerate(gt_bugs):
            if gt_match[j] is None and report_matches(r, g, page_id):
                gt_match[j], status[i] = i, "TP"
                break
    matched_keys = {canonical(reports[i], page_id) for i in gt_match if i is not None}
    for i, r in enumerate(reports):                       # pass 2: duplicates vs false positives
        if status[i] is None:
            status[i] = "dup" if canonical(r, page_id) in matched_keys else "FP"
    tp = status.count("TP")
    return {"tp": tp, "fp": status.count("FP"), "dup": status.count("dup"),
            "fn": len(gt_bugs) - tp, "status": status, "gt_match": gt_match}


def prf(tp, fp, fn):
    p = tp / (tp + fp) if tp + fp else None
    r = tp / (tp + fn) if tp + fn else None
    if p is None and r is None:
        f = None
    elif not p or not r:
        f = 0.0
    else:
        f = 2 * p * r / (p + r)
    return p, r, f


def _mean(xs):
    xs = [x for x in xs if x is not None]
    return sum(xs) / len(xs) if xs else None


# ----------------------------------------------------------------------------- loading
def _load(path, default=None):
    if not os.path.exists(path):
        return default
    with open(path) as f:
        return json.load(f)


def resolve(root, p):
    return p if os.path.isabs(p) else os.path.join(root, p)


def load_pages(root, split, gt_dir, split_file="configs/split.json"):
    sp = _load(resolve(root, split_file))
    cats = {}
    if sp:
        cats = sp.get("categories", {})
        pages = (sp.get("dev", []) + sp.get("test", [])) if split == "all" else sp.get(split, [])
        src = split_file
    else:
        pages = sorted(f[:-5] for f in os.listdir(gt_dir) if f.endswith(".json")) if os.path.isdir(gt_dir) else []
        src = "all ground-truth files (no %s)" % split_file
        log("[eval] %s not found: evaluating all %d pages with ground truth" % (split_file, len(pages)))
    return pages, cats, src


def load_method(results_dir, m, pid):
    d = os.path.join(results_dir, m, pid)
    bugs = _load(os.path.join(d, "bugs.json"))
    return {"bugs": bugs if bugs is not None else [], "has_bugs": bugs is not None,
            "cost": _load(os.path.join(d, "cost.json")), "trace": _load(os.path.join(d, "trace.json")),
            "assertions": _load(os.path.join(d, "assertions.json"))}


def gt_stats(g):
    iv = intervals(g.get("widths"), g.get("type"))
    span = sum(hi - lo + STEP for lo, hi in iv)
    hits = [w for w in SAMPLED if any(lo - SAMPLE_TOL <= w <= hi + SAMPLE_TOL for lo, hi in iv)]
    return span, hits


# ----------------------------------------------------------------------------- evaluation
def evaluate(root, split="test", results="results", gt="data/ground_truth", oracle="data/oracle",
             split_file="configs/split.json", gold="data/gold_assertions"):
    results_dir, gt_dir, oracle_dir = resolve(root, results), resolve(root, gt), resolve(root, oracle)
    pages, cats, page_src = load_pages(root, split, gt_dir, split_file)
    methods = [m for m in METHODS if os.path.isdir(os.path.join(results_dir, m))]
    missing_methods = [m for m in METHODS if m not in methods]
    if missing_methods:
        log("[eval] skipping methods without results: %s" % " ".join(missing_methods))
    gts, oracles, skipped = {}, {}, []
    for pid in pages:
        g = _load(os.path.join(gt_dir, pid + ".json"))
        if g is None:
            skipped.append(pid)
            log("[eval] WARNING: no ground truth for %s - page skipped" % pid)
            continue
        gts[pid] = g
        oracles[pid] = _load(os.path.join(oracle_dir, pid + ".json"))
    pages = [p for p in pages if p in gts]

    M = {"config": {"root": os.path.relpath(os.path.abspath(root), os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "split": split, "page_source": page_src, "pages": pages,
                    "pages_without_ground_truth": skipped, "methods": methods, "methods_missing": missing_methods,
                    "widen_px": WIDEN, "oracle_step_px": STEP, "sampled_widths": list(SAMPLED),
                    "sample_tolerance_px": SAMPLE_TOL, "narrow_span_px": NARROW_SPAN,
                    "oracle_check": ORACLE_CHECK_SRC,
                    "precision_definition": "TP/(TP+FP); duplicates excluded (precision_raw = TP/#reports)"},
         "pages": {}, "methods": {}, "per_type": {}, "per_category": {}, "cost": {}, "m4": {}, "gt_bugs": [],
         "width": {}}

    # per-GT-bug records (RQ3)
    gt_rec = {}
    for pid in pages:
        for j, g in enumerate(gts[pid]):
            span, hits = gt_stats(g)
            rec = {"page_id": pid, "type": g.get("type"), "elements": g.get("elements"), "id": g.get("id"),
                   "widths": intervals(g.get("widths"), g.get("type")), "span_px": span, "sampled_hits": hits,
                   "narrow": span <= NARROW_SPAN or not hits, "off_sample": not hits, "matched_by": {}}
            gt_rec[(pid, j)] = rec
            M["gt_bugs"].append(rec)

    for m in methods:
        tot = dict(reports=0, tp=0, fp=0, fn=0, dup=0, confirmed=0, confirm_den=0, oracle_errors=0,
                   missing_widths=0, assertions=None)
        per_page_prf, missing_pages = [], []
        cost_sum = {k: 0.0 for k in ("wall_seconds", "solver_calls", "solver_seconds", "llm_calls",
                                     "input_tokens", "output_tokens")}
        cost_pages, extra_sum, extra_pages = 0, {}, 0
        dropped_cnt, dropped_cov, dropped_list = 0, 0, []
        by_type = {t: {"gt": 0, "tp": 0, "reports": 0, "fp": 0} for t in TYPES}
        by_cat = {}
        for pid in pages:
            d = load_method(results_dir, m, pid)
            if not d["has_bugs"]:
                missing_pages.append(pid)
            reps = [r for r in d["bugs"] if (r.get("page_id") or pid) == pid]
            tot["missing_widths"] += sum(1 for r in reps if not r.get("widths"))
            res = match_page(gts[pid], reps, pid)
            for k in ("tp", "fp", "fn", "dup"):
                tot[k] += res[k]
            tot["reports"] += len(reps)
            if isinstance(d["assertions"], list):
                tot["assertions"] = (tot["assertions"] or 0) + len(d["assertions"])
            p, r, f = prf(res["tp"], res["fp"], res["fn"])
            # oracle-confirmed precision over non-duplicate reports
            conf, den, oerr = 0, 0, 0
            orc = oracles.get(pid)
            if orc is not None:
                for rep, st in zip(reps, res["status"]):
                    if st == "dup":
                        continue
                    den += 1
                    try:
                        if ORACLE_CHECK(rep, orc):
                            conf += 1
                    except ORACLE_ERRORS:
                        oerr += 1
            tot["confirmed"] += conf
            tot["confirm_den"] += den
            tot["oracle_errors"] += oerr
            M["pages"].setdefault(pid, {})[m] = {"reports": len(reps), "tp": res["tp"], "fp": res["fp"],
                                                 "fn": res["fn"], "dup": res["dup"], "precision": p, "recall": r,
                                                 "f1": f, "oracle_confirmed": conf if orc is not None else None,
                                                 "has_results": d["has_bugs"]}
            per_page_prf.append((p, r, f))
            for j, g in enumerate(gts[pid]):
                t = g.get("type")
                if t in by_type:
                    by_type[t]["gt"] += 1
                    by_type[t]["tp"] += res["gt_match"][j] is not None
                gt_rec[(pid, j)]["matched_by"][m] = res["gt_match"][j] is not None
            for rep, st in zip(reps, res["status"]):
                t = rep.get("type")
                if t in by_type and st != "dup":
                    by_type[t]["reports"] += 1
                    by_type[t]["fp"] += st == "FP"
            c = cats.get(pid, "uncategorised")
            bc = by_cat.setdefault(c, {"tp": 0, "fp": 0, "fn": 0, "pages": 0})
            bc["pages"] += 1
            for k in ("tp", "fp", "fn"):
                bc[k] += res[k]
            # cost (§9)
            cost = d["cost"]
            if cost:
                cost_pages += 1
                for k in cost_sum:
                    cost_sum[k] += float(cost.get(k) or 0)
                ex = cost.get("extra") or {}
                if ex:
                    extra_pages += 1
                for k, v in ex.items():
                    if isinstance(v, (int, float)) and not isinstance(v, bool):
                        extra_sum[k] = extra_sum.get(k, 0) + v
            # real bugs wrongly dropped by refinement (needs trace["dropped"])
            tr = d["trace"]
            if isinstance(tr, dict) and isinstance(tr.get("dropped"), list):
                dropped_cov += 1
                for j, g in enumerate(gts[pid]):
                    if res["gt_match"][j] is not None:
                        continue
                    for a in tr["dropped"]:
                        if canonical(a, pid) == canonical(g, pid) and a.get("cex_width") is not None:
                            dropped_cnt += 1
                            dropped_list.append({"page_id": pid, "type": g.get("type"), "elements": g.get("elements"),
                                                 "gt_widths": g.get("widths"), "cex_width": a.get("cex_width"),
                                                 "verdict": a.get("verdict")})
                            break
        P, R, F = prf(tot["tp"], tot["fp"], tot["fn"])
        M["methods"][m] = dict(tot, precision=P, recall=R, f1=F,
                               precision_raw=tot["tp"] / tot["reports"] if tot["reports"] else None,
                               oracle_confirmed_precision=(tot["confirmed"] / tot["confirm_den"]
                                                           if tot["confirm_den"] else None),
                               macro_precision=_mean(x[0] for x in per_page_prf),
                               macro_recall=_mean(x[1] for x in per_page_prf),
                               macro_f1=_mean(x[2] for x in per_page_prf),
                               pages_without_results=missing_pages)
        for t in TYPES:
            bt = by_type[t]
            bt["recall"] = bt["tp"] / bt["gt"] if bt["gt"] else None
        M["per_type"][m] = by_type
        for c, bc in by_cat.items():
            bc["precision"], bc["recall"], bc["f1"] = prf(bc["tp"], bc["fp"], bc["fn"])
        M["per_category"][m] = by_cat
        M["cost"][m] = dict(cost_sum, pages_with_cost=cost_pages,
                            wall_seconds_per_page=cost_sum["wall_seconds"] / cost_pages if cost_pages else None)
        M["m4"][m] = {"extra_sum": extra_sum, "pages_with_extra": extra_pages,
                      "real_bugs_wrongly_dropped": dropped_cnt if dropped_cov else None,
                      "pages_with_dropped_trace": dropped_cov, "wrongly_dropped": dropped_list}
        if missing_pages:
            log("[eval] WARNING: %s has no bugs.json for %d page(s): %s" % (m, len(missing_pages), " ".join(missing_pages)))

    # RQ3 width analysis
    allg = M["gt_bugs"]
    groups = {"all": allg, "narrow": [g for g in allg if g["narrow"]],
              "off_sample": [g for g in allg if g["off_sample"]],
              "wide": [g for g in allg if not g["narrow"]]}
    spans = [g["span_px"] for g in allg]
    W = {"n_gt": len(allg), "n_narrow": len(groups["narrow"]), "n_off_sample": len(groups["off_sample"]),
         "n_wide": len(groups["wide"]), "span_median": statistics.median(spans) if spans else None,
         "span_min": min(spans) if spans else None, "span_max": max(spans) if spans else None,
         "recall": {}}
    for m in methods:
        W["recall"][m] = {k: (sum(g["matched_by"].get(m, False) for g in v) / len(v) if v else None)
                          for k, v in groups.items()}
        W["recall"][m].update({"tp_" + k: sum(g["matched_by"].get(m, False) for g in v) for k, v in groups.items()})
    M["width"] = W
    # subjects
    for pid in pages:
        gl = _load(os.path.join(resolve(root, gold), pid + ".json"))
        orc = oracles.get(pid)
        M["pages"].setdefault(pid, {})["_subject"] = {
            "category": cats.get(pid), "elements": len(orc["boxes"]) if orc else None,
            "gold_relations": len(gl) if isinstance(gl, list) else None, "gt_bugs": len(gts[pid]),
            "gt_off_sample": sum(1 for g in allg if g["page_id"] == pid and g["off_sample"])}
    return M


# ----------------------------------------------------------------------------- tables
def f2(x, nd=2):
    return "n/a" if x is None else ("%.*f" % (nd, x))


def fint(x):
    return "n/a" if x is None else ("%d" % round(x))


def tex_escape(s):
    return str(s).replace("\\", r"\textbackslash{}").replace("_", r"\_").replace("&", r"\&").replace("%", r"\%") \
        .replace("#", r"\#")


def write_table(out_dir, name, header, rows, align, caption_comment):
    md = ["<!-- %s -->" % caption_comment, "| " + " | ".join(header) + " |",
          "|" + "|".join("---:" if a == "r" else ":---" for a in align) + "|"]
    md += ["| " + " | ".join(str(c) for c in r) + " |" for r in rows if r != "MIDRULE"]
    with open(os.path.join(out_dir, name + ".md"), "w") as f:
        f.write("\n".join(md) + "\n")
    tex = ["%% %s (generated by scripts/eval.py; do not edit)" % caption_comment,
           r"\begin{tabular}{%s}" % "".join(align), r"\toprule",
           " & ".join(tex_escape(h) for h in header) + r" \\", r"\midrule"]
    for r in rows:
        if r == "MIDRULE":
            tex.append(r"\midrule")
            continue
        tex.append(" & ".join(tex_escape(c).replace("n/a", "--") for c in r) + r" \\")
    tex += [r"\bottomrule", r"\end{tabular}"]
    with open(os.path.join(out_dir, name + ".tex"), "w") as f:
        f.write("\n".join(tex) + "\n")


def write_tables(M, out_dir):
    os.makedirs(out_dir, exist_ok=True)
    ms = M["config"]["methods"]
    n_pages = len(M["config"]["pages"])
    n_gt = M["width"]["n_gt"]
    # 1. main P/R/F1
    rows = []
    for m in ms:
        x = M["methods"][m]
        rows.append([m, x["reports"], x["tp"], x["fp"], x["dup"], x["fn"], f2(x["precision"]), f2(x["recall"]),
                     f2(x["f1"]), f2(x["oracle_confirmed_precision"]), f2(x["macro_f1"])])
    write_table(out_dir, "main", ["Method", "Reports", "TP", "FP", "Dup", "FN", "P", "R", "F1", "P (oracle)",
                                  "Macro F1"], rows, "lrrrrrrrrrr",
                "Main results, split=%s, %d pages, %d GT bugs; micro-averaged P/R/F1" % (M["config"]["split"],
                                                                                          n_pages, n_gt))
    # 2. per-type recall
    rows = []
    for t in TYPES:
        ngt = M["per_type"][ms[0]][t]["gt"] if ms else 0
        if not ngt:
            continue
        rows.append([t, ngt] + [f2(M["per_type"][m][t]["recall"]) for m in ms])
    rows += ["MIDRULE", ["all", n_gt] + [f2(M["methods"][m]["recall"]) for m in ms]]
    write_table(out_dir, "per_type", ["Relation", "GT"] + ms, rows, "lr" + "r" * len(ms),
                "Recall per relation type (types without GT bugs omitted)")
    # 3. cost
    rows = []
    for m in ms:
        c = M["cost"][m]
        rows.append([m, c["pages_with_cost"], f2(c["wall_seconds"] / 60, 1), f2(c["wall_seconds_per_page"], 0),
                     fint(c["solver_calls"]), f2(c["solver_seconds"] / 60, 1), fint(c["llm_calls"]),
                     f2(c["input_tokens"] / 1000, 1), f2(c["output_tokens"] / 1000, 1)])
    write_table(out_dir, "cost", ["Method", "Pages", "Seq. time (min)", "Seq./page (s)", "Solver calls", "Solver (min)",
                                  "LLM calls", "In tok (k)", "Out tok (k)"], rows, "lrrrrrrrr",
                "Cost summed over pages (from results/<M>/<page>/cost.json); Seq. time = sum of per-call solver + LLM seconds (sequential-equivalent; elapsed time is lower with parallelism)")
    # 4. M4 refinement
    rows = []
    for m in [m for m in ("M4", "M4nr") if m in ms]:
        e = M["m4"][m]["extra_sum"]
        g = lambda k: fint(e.get(k)) if k in e else "n/a"  # noqa: E731
        rows.append([m, g("assertions_initial"), g("spurious"), g("dropped"), g("revised"),
                     g("confirmed_bugs"), M["methods"][m]["tp"], fint(M["m4"][m]["real_bugs_wrongly_dropped"])])
    write_table(out_dir, "m4", ["Method", "Initial", "Spurious", "Wrong-assert.", "Revised", "Reported", "TP",
                                "Real bugs dropped"], rows, "lrrrrrrr",
                "Refinement statistics (cost.json extra, summed); real bugs dropped needs trace.json['dropped']")
    # 5. RQ3 width table
    W = M["width"]
    rows = [[m, f2(W["recall"][m]["all"]), f2(W["recall"][m]["wide"]), f2(W["recall"][m]["narrow"]),
             f2(W["recall"][m]["off_sample"])] for m in ms]
    write_table(out_dir, "width", ["Method", "R all (n=%d)" % W["n_gt"], "R wide (n=%d)" % W["n_wide"],
                                   "R narrow (n=%d)" % W["n_narrow"], "R off-sample (n=%d)" % W["n_off_sample"]],
                rows, "lrrrr",
                "RQ3 recall by violating width span; narrow = span <= %d px or not visible at %s +- %d px; "
                "off-sample = not visible at any of those widths; median span %s px"
                % (NARROW_SPAN, "/".join(map(str, SAMPLED)), SAMPLE_TOL, fint(W["span_median"])))
    # 1b. main table in the exact column layout of report/sections/evaluation.tex (tab:main), with its macros
    macro = {"M1": r"\Mone (generic)", "M2": r"\Mtwo (gold)", "M3": r"\Mthree (vision)", "M4nr": r"\Mfournr",
             "M4": r"\Mfour (ours)", "M3c": r"\Mthree{} + checklist$^\dagger$",
             "M4s4": r"\Mfour{} rel., 4 widths$^\dagger$"}
    lines = ["% Rows for Table tab:main (generated by scripts/eval.py; do not edit). Columns:",
             "% Method & #Asrt & #Rep (non-duplicate) & TP & P & R & F1 & P_oc",
             r"\begin{tabular}{@{}lrrrrrrr@{}}", r"\toprule",
             r"Method & \#Asrt & \#Rep & TP & P & R & F1 & P$_\text{oc}$ \\", r"\midrule"]
    for m in [m for m in ("M1", "M2", "M3", "M4nr", "M4") if m in ms]:
        x = M["methods"][m]
        cells = [macro[m], "--" if x["assertions"] is None else str(x["assertions"]), str(x["tp"] + x["fp"]),
                 str(x["tp"])] + [f2(x[k]).replace("n/a", "--") for k in ("precision", "recall", "f1",
                                                                          "oracle_confirmed_precision")]
        lines.append(" & ".join(cells) + r" \\")
    post = [m for m in ("M3c", "M4s4") if m in ms]
    if post:
        lines.append(r"\midrule")
        for m in post:
            x = M["methods"][m]
            cells = [macro[m], "--" if x["assertions"] is None else str(x["assertions"]), str(x["tp"] + x["fp"]),
                     str(x["tp"])] + [f2(x[k]).replace("n/a", "--") for k in ("precision", "recall", "f1",
                                                                              "oracle_confirmed_precision")]
            lines.append(" & ".join(cells) + r" \\")
    lines += [r"\midrule", r"\multicolumn{8}{@{}l}{Ground-truth bugs: %d on %d pages} \\" % (n_gt, n_pages),
              r"\bottomrule", r"\end{tabular}"]
    with open(os.path.join(out_dir, "main_paper.tex"), "w") as f:
        f.write("\n".join(lines) + "\n")
    # 6. subjects
    rows = []
    for pid in M["config"]["pages"]:
        sj = M["pages"][pid]["_subject"]
        rows.append([pid, sj["category"] or "n/a", fint(sj["elements"]), fint(sj["gold_relations"]), sj["gt_bugs"],
                     sj["gt_off_sample"]])
    write_table(out_dir, "subjects", ["Page", "Category", "Elements", "GT rules", "GT bugs", "Off-sample"], rows,
                "llrrrr", "Subjects: elements with an id (oracle), gold relations, GT bugs, GT bugs invisible at "
                          "the M3 widths")
    with open(os.path.join(out_dir, "metrics.json"), "w") as f:
        json.dump(M, f, indent=1, default=lambda o: None if isinstance(o, float) and math.isnan(o) else o)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--root", default=REPO, help="base directory for all relative paths (fake data: tests/eval/fake)")
    ap.add_argument("--split", default="test", choices=["test", "dev", "all"])
    ap.add_argument("--results", default="results")
    ap.add_argument("--gt", default="data/ground_truth")
    ap.add_argument("--oracle", default="data/oracle")
    ap.add_argument("--gold", default="data/gold_assertions")
    ap.add_argument("--split-file", default="configs/split.json")
    ap.add_argument("--tables", default=None, help="output dir (default <root>/results/tables[/<split>])")
    a = ap.parse_args(argv)
    root = os.path.abspath(a.root)
    M = evaluate(root, a.split, a.results, a.gt, a.oracle, a.split_file, a.gold)
    out = a.tables or os.path.join(root, "results", "tables", *([] if a.split == "test" else [a.split]))
    out = resolve(root, out)
    write_tables(M, out)
    print("split=%s pages=%d GT bugs=%d oracle_check=%s -> %s" % (a.split, len(M["config"]["pages"]),
                                                                  M["width"]["n_gt"], ORACLE_CHECK_SRC, out))
    print("%-5s %7s %4s %4s %4s %4s %5s %5s %5s %7s" % ("M", "reports", "TP", "FP", "dup", "FN", "P", "R", "F1",
                                                       "P(orc)"))
    for m in M["config"]["methods"]:
        x = M["methods"][m]
        print("%-5s %7d %4d %4d %4d %4d %5s %5s %5s %7s" % (m, x["reports"], x["tp"], x["fp"], x["dup"], x["fn"],
                                                            f2(x["precision"]), f2(x["recall"]), f2(x["f1"]),
                                                            f2(x["oracle_confirmed_precision"])))
    return M


if __name__ == "__main__":
    main()
