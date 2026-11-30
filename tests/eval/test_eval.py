#!/usr/bin/env python3
"""Self-test for scripts/eval.py (matching rule of configs/interfaces.md §8) on hand-made cases and the fake dataset.

    env/venv/bin/python tests/eval/test_eval.py        (also works under pytest)
"""
import importlib.util, os, subprocess, sys

REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
FAKE = os.path.join(REPO, "tests", "eval", "fake")
PY = sys.executable


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


ev = _load("eval_mod", os.path.join(REPO, "scripts", "eval.py"))


def B(t, els, w, pid="p"):
    return {"page_id": pid, "type": t, "elements": els, "widths": w}


def test_matching_rules():
    gt = [B("non_overlap", ["a", "b"], [[400, 480]]), B("above", ["a", "b"], [[1000, 1000]])]
    # true positive with width overlap; unordered key (elements reversed)
    r = ev.match_page(gt, [B("non_overlap", ["b", "a"], [450, 450])], "p")
    assert (r["tp"], r["fp"], r["fn"], r["dup"]) == (1, 0, 1, 0), r
    # widening: gap of exactly 32 px still matches (both sides widened by 16), 33 px does not
    assert ev.match_page(gt, [B("non_overlap", ["a", "b"], [512, 512])], "p")["tp"] == 1
    r = ev.match_page(gt, [B("non_overlap", ["a", "b"], [513, 513])], "p")
    assert (r["tp"], r["fp"], r["fn"]) == (0, 1, 2), r          # width mismatch -> FP + FN
    # ordered type: reversed elements is a different key -> FP
    r = ev.match_page(gt, [B("above", ["b", "a"], [1000, 1000])], "p")
    assert (r["tp"], r["fp"]) == (0, 1), r
    # duplicates: same key as an already-matched report -> dup, regardless of width and of order
    reps = [B("non_overlap", ["a", "b"], [1500, 1500]), B("non_overlap", ["b", "a"], [420, 420]),
            B("non_overlap", ["a", "b"], [460, 460])]
    r = ev.match_page(gt, reps, "p")
    assert r["status"] == ["dup", "TP", "dup"] and (r["tp"], r["fp"], r["dup"], r["fn"]) == (1, 0, 2, 1), r
    # a GT bug with two intervals is still one bug
    gt2 = [B("in_viewport", ["n"], [[320, 344], [900, 912]])]
    r = ev.match_page(gt2, [B("in_viewport", ["n"], [920, 920]), B("in_viewport", ["n"], [330, 330])], "p")
    assert (r["tp"], r["dup"], r["fn"]) == (1, 1, 0), r
    # wrong page id never matches
    assert ev.match_page(gt, [B("non_overlap", ["a", "b"], [450, 450], pid="q")], "p")["tp"] == 0
    # P/R/F1 conventions
    assert ev.prf(0, 0, 0) == (None, None, None) and ev.prf(0, 0, 2)[2] == 0.0


def test_oracle_check_agrees_with_fallback():
    fake = _load("fake_mod", os.path.join(REPO, "scripts", "make_fake_data.py"))
    for orc, gold in ((fake.oracle_p1(), fake.GOLD["p1_v1"]), (fake.oracle_p2(), fake.GOLD["p2_v1"])):
        for t, els in gold:
            rel = {"type": t, "elements": els}
            assert ev.ORACLE_CHECK(rel, orc) == ev.fallback_check(rel, orc), (t, els)


def test_fake_dataset_end_to_end():
    subprocess.run([PY, os.path.join(REPO, "scripts", "make_fake_data.py"), "--root", FAKE], check=True)
    M = ev.evaluate(FAKE, "test")
    m1 = M["methods"]["M1"]
    assert (m1["reports"], m1["tp"], m1["fp"], m1["dup"], m1["fn"]) == (5, 2, 2, 1, 3), m1
    assert abs(m1["oracle_confirmed_precision"] - 0.75) < 1e-9 and abs(m1["macro_f1"] - 0.5) < 1e-9
    assert m1["assertions"] == 5 + 4 and M["methods"]["M3"]["assertions"] is None
    assert M["pages"]["p1_v1"]["_subject"]["elements"] == 6 and M["pages"]["p1_v1"]["_subject"]["gold_relations"] == 5
    m3 = M["methods"]["M3"]
    assert (m3["tp"], m3["fp"], m3["oracle_errors"]) == (3, 1, 1), m3
    m4 = M["methods"]["M4"]
    assert (m4["tp"], m4["fp"], m4["fn"]) == (4, 1, 1), m4
    assert M["m4"]["M4"]["real_bugs_wrongly_dropped"] == 1 and M["m4"]["M4nr"]["real_bugs_wrongly_dropped"] is None
    assert M["per_type"]["M2"]["contained"]["recall"] == 1.0
    W = M["width"]
    assert (W["n_gt"], W["n_narrow"], W["n_off_sample"]) == (5, 3, 3), W
    assert M["cost"]["M4"]["llm_calls"] == 10 and M["cost"]["M3"]["solver_calls"] == 0
    subprocess.run([PY, os.path.join(REPO, "scripts", "eval.py"), "--root", FAKE], check=True,
                   stdout=subprocess.DEVNULL)
    assert os.path.getsize(os.path.join(FAKE, "results", "tables", "main_paper.tex")) > 0
    for n in ("main", "per_type", "cost", "m4", "width", "subjects"):
        for ext in ("md", "tex"):
            assert os.path.getsize(os.path.join(FAKE, "results", "tables", "%s.%s" % (n, ext))) > 0


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_") and callable(fn):
            fn()
            print("ok", name)
