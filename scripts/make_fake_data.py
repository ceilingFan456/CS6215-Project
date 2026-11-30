#!/usr/bin/env python3
"""Create a tiny fake dataset (2 pages, 5 methods) for testing scripts/eval.py and scripts/make_figures.py.

    env/venv/bin/python scripts/make_fake_data.py [--root tests/eval/fake]
    env/venv/bin/python scripts/eval.py --root tests/eval/fake
    env/venv/bin/python scripts/make_figures.py --root tests/eval/fake

Layout written under <root> mirrors the real repo: configs/split.json, data/{oracle,gold_assertions,ground_truth},
results/{M1,M2,M3,M4,M4nr}/<page_id>/{bugs.json,cost.json[,trace.json]}.
The ground truth is derived from the gold relations with the same oracle check eval.py uses.
The expected evaluation numbers are asserted in tests/eval/test_eval.py.
"""
import argparse, importlib.util, json, os, shutil

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WIDTHS = list(range(320, 1921, 8))


def _eval_mod():
    spec = importlib.util.spec_from_file_location("eval_mod", os.path.join(REPO, "scripts", "eval.py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def oracle_p1():
    """Sidebar page. Bugs: sidebar/main overlap below 700 px; nav overflows below 410 px;
    badge pokes out of the header only for 904-936 px (narrow, invisible at 320/768/1280/1920)."""
    b = {k: {} for k in ("header", "badge", "nav", "sidebar", "main", "footer")}
    for w in WIDTHS:
        k = str(w)
        b["header"][k] = [0, 0, w, 80]
        b["badge"][k] = [20, -10 if 900 <= w <= 936 else 10, 120, 40]
        b["nav"][k] = [10, 40, 410, 70]
        b["sidebar"][k] = [0, 80, 250, 600]
        b["main"][k] = [260 if w >= 700 else 200, 80, w, 600]
        b["footer"][k] = [0, 600, w, 700]
    return {"page_id": "p1_v1", "widths": WIDTHS, "vw": {str(w): w for w in WIDTHS}, "boxes": b}


def oracle_p2():
    """Card grid. Bugs (desktop range): card-2 narrower than card-1 up to 1200 px; card-3 wraps below 1104 px."""
    b = {k: {} for k in ("grid", "card-1", "card-2", "card-3")}
    for w in WIDTHS:
        k = str(w)
        cw = (w - 40) // 3
        b["grid"][k] = [0, 0, w, 900]
        b["card-1"][k] = [10, 10, 10 + cw, 310]
        b["card-2"][k] = [20 + cw, 10, 20 + cw + (cw - 30 if w <= 1200 else cw), 310]
        b["card-3"][k] = ([10, 320, 10 + cw, 620] if w < 1104 else [30 + 2 * cw, 10, 30 + 3 * cw, 310])
    return {"page_id": "p2_v1", "widths": WIDTHS, "vw": {str(w): w for w in WIDTHS}, "boxes": b}


def rel(pid, n, t, els, src="gold"):
    return {"id": "%s:%s:%03d" % (pid, src, n), "page_id": pid, "type": t, "elements": els, "source": src,
            "drafted_by": "agent"}


GOLD = {
    "p1_v1": [("non_overlap", ["sidebar", "main"]), ("in_viewport", ["nav"]), ("contained", ["badge", "header"]),
              ("above", ["main", "footer"]), ("left_of", ["sidebar", "main"])],
    "p2_v1": [("equal_width", ["card-1", "card-2"]), ("same_row", ["card-3", "card-2"]),
              ("non_overlap", ["card-1", "card-3"])],
}

# (type, elements, widths) per method and page; comments give the expected matching outcome
BUGS = {
    "M1": {"p1_v1": [("non_overlap", ["main", "sidebar"], [500, 500]),   # TP (unordered key, reversed elements)
                     ("non_overlap", ["sidebar", "main"], [600, 600]),   # dup of the TP above
                     ("in_viewport", ["nav"], [800, 800]),               # width mismatch -> FP (+ FN), oracle-confirmed
                     ("above", ["main", "footer"], [500, 500])],         # FP, not oracle-confirmed
           "p2_v1": [("equal_width", ["card-2", "card-1"], [1210, 1210])]},  # TP thanks to +-16 px widening
    "M2": {"p1_v1": [("contained", ["badge", "header"], [950, 950])],    # TP (936+16 >= 950-16)
           "p2_v1": []},
    "M3": {"p1_v1": [("non_overlap", ["sidebar", "main"], [320, 768]),   # TP
                     ("in_viewport", ["nav"], [320, 320]),               # TP
                     ("non_overlap", ["logo", "header"], [320, 320])],   # FP, unknown element (oracle error)
           "p2_v1": [("same_row", ["card-2", "card-3"], [1024, 1024])]},  # TP
    "M4": {"p1_v1": [("non_overlap", ["sidebar", "main"], [412.3, 412.3]),
                     ("in_viewport", ["nav"], [330, 330]),
                     ("contained", ["badge", "header"], [920, 920])],
           "p2_v1": [("equal_width", ["card-1", "card-2"], [1100, 1100]),
                     ("left_of", ["card-1", "card-2"], [1500, 1500])]},  # FP (holds in oracle)
    "M4nr": {"p1_v1": [("non_overlap", ["sidebar", "main"], [412.3, 412.3]),
                       ("in_viewport", ["nav"], [330, 330]),
                       ("contained", ["badge", "header"], [920, 920]),
                       ("above", ["sidebar", "footer"], [1300, 1300])],  # FP
             "p2_v1": [("equal_width", ["card-1", "card-2"], [1100, 1100]),
                       ("same_row", ["card-2", "card-3"], [1050, 1050]),
                       ("left_of", ["card-1", "card-2"], [1500, 1500])]},
}

COST = {  # method: (wall, solver_calls, solver_seconds, llm_calls, in_tok, out_tok) per page
    "M1": (120.0, 6, 90.0, 0, 0, 0), "M2": (200.0, 12, 170.0, 0, 0, 0), "M3": (40.0, 0, 0.0, 1, 9000, 700),
    "M4": (600.0, 20, 400.0, 5, 40000, 6000), "M4nr": (300.0, 10, 200.0, 1, 12000, 2000)}


def write(path, obj):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w") as f:
        json.dump(obj, f, indent=1)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=os.path.join(REPO, "tests", "eval", "fake"))
    a = ap.parse_args()
    root = os.path.abspath(a.root)
    for sub in ("configs", "data", "results"):
        shutil.rmtree(os.path.join(root, sub), ignore_errors=True)
    ev = _eval_mod()
    oracles = {"p1_v1": oracle_p1(), "p2_v1": oracle_p2()}
    write(os.path.join(root, "configs", "split.json"),
          {"dev": [], "test": ["p1_v1", "p2_v1"], "categories": {"p1_v1": "sidebar", "p2_v1": "grid"}})
    for pid, orc in oracles.items():
        write(os.path.join(root, "data", "oracle", pid + ".json"), orc)
        gold = [rel(pid, i + 1, t, e) for i, (t, e) in enumerate(GOLD[pid])]
        write(os.path.join(root, "data", "gold_assertions", pid + ".json"), gold)
        gt = []
        for g in gold:
            iv = ev.ORACLE_CHECK(g, orc)
            if iv:
                gt.append(dict(g, widths=iv))
        write(os.path.join(root, "data", "ground_truth", pid + ".json"), gt)
    for m, pages in BUGS.items():
        for pid, bugs in pages.items():
            d = os.path.join(root, "results", m, pid)
            out = []
            for i, (t, e, w) in enumerate(bugs):
                out.append({"page_id": pid, "type": t, "elements": e, "widths": w, "method": m,
                            "evidence": "fake cex at %spx" % w[0], "assertion_id": "%s:%s:%03d" % (pid, m, i + 1)})
            write(os.path.join(d, "bugs.json"), out)
            if m != "M3":  # assertion-based methods: one assertion per report plus 2 that held
                asr = [{"id": b["assertion_id"], "page_id": pid, "type": b["type"], "elements": b["elements"],
                        "source": m} for b in out]
                asr += [{"id": "%s:%s:h%d" % (pid, m, k), "page_id": pid, "type": "above",
                         "elements": ["x%d" % k, "y%d" % k], "source": m} for k in range(2)]
                write(os.path.join(d, "assertions.json"), asr)
            wall, sc, ss, lc, it, ot = COST[m]
            cost = {"method": m, "page_id": pid, "wall_seconds": wall, "solver_calls": sc, "solver_seconds": ss,
                    "llm_calls": lc, "input_tokens": it, "output_tokens": ot, "extra": {}}
            if m in ("M4", "M4nr"):
                cost["extra"] = {"assertions_initial": 8, "refine_rounds": 2 if m == "M4" else 0,
                                 "revised": 2 if m == "M4" else 0, "dropped": 1 if m == "M4" else 0,
                                 "confirmed_bugs": len(bugs)}
            write(os.path.join(d, "cost.json"), cost)
            if m in ("M3", "M4", "M4nr"):
                trace = {"calls": []}
                if m == "M4":
                    trace["dropped"] = ([{"page_id": pid, "type": "same_row", "elements": ["card-3", "card-2"],
                                          "verdict": "intended_reflow", "cex_width": 1050.0}]
                                        if pid == "p2_v1" else [])
                write(os.path.join(d, "trace.json"), trace)
    print("fake dataset written to", root)


if __name__ == "__main__":
    main()
