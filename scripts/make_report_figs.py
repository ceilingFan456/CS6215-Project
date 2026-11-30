"""Evaluation figures for the report (vector PDF), using the REPORT method names:
report M1 = code M1 (symbolic), M2 = code M3 (LLM only), M3 = code M4 (hybrid), M4 = code M2 (solver + ground-truth rules),
M3-nr = code M4nr, M2+ = code M3c, M3-4w = code M4s4.
-> report/figs/results.pdf (P/R/F1 + TP/FP/FN counts), report/figs/extensions.pdf"""
import json, os
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 7, "axes.linewidth": 0.6, "pdf.fonttype": 42})
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
M = json.load(open(os.path.join(ROOT, "results", "tables", "metrics.json")))["methods"]
OUT = os.path.join(ROOT, "report", "figs")
os.makedirs(OUT, exist_ok=True)
C = {"precision": "#4C78A8", "recall": "#F58518", "f1": "#54A24B", "tp": "#54A24B", "fp": "#E45756", "fn": "#BAB0AC"}


def bars(ax, order, ref=None):
    w = 0.26
    for k, (key, lab) in enumerate([("precision", "Precision"), ("recall", "Recall"), ("f1", "F1")]):
        xs = [i + (k - 1) * w for i in range(len(order))]
        ys = [M[code][key] or 0 for code, _ in order]
        ax.bar(xs, ys, w, label=lab, color=C[key], edgecolor="white", linewidth=0.4)
        for x, y in zip(xs, ys):
            ax.text(x, y + 0.015, f"{y:.2f}", ha="center", va="bottom", fontsize=4.6, rotation=90)
    if ref is not None:
        ax.axvspan(ref - 0.5, ref + 0.5, color="#f0f0f0", zorder=-1)
        ax.text(ref, 1.13, "reference", ha="center", fontsize=5.8, color="#666")
    ax.set_xticks(range(len(order))); ax.set_xticklabels([l for _, l in order])
    ax.set_ylim(0, 1.25); ax.set_yticks([0, 0.25, 0.5, 0.75, 1.0])
    ax.spines[["top", "right"]].set_visible(False)
    ax.grid(axis="y", color="#e6e6e6", linewidth=0.5); ax.set_axisbelow(True)


# ---- Figure: main results
main = [("M1", "M1\nsymbolic"), ("M3", "M2\nLLM only"), ("M4", "M3\nhybrid\n(ours)"), ("M2", "M4\nsolver +\nGT rules")]
fig, (a, b) = plt.subplots(1, 2, figsize=(7.0, 2.3), gridspec_kw={"width_ratios": [1.25, 1]})
bars(a, main, ref=3)
a.legend(ncol=3, frameon=False, loc="upper left", bbox_to_anchor=(0, 1.16), fontsize=6.5)
a.set_title("(a) Precision, recall and F1", fontsize=7.5, loc="left", pad=14)
labels = [l for _, l in main]
tp = [M[c]["tp"] for c, _ in main]; fp = [M[c]["fp"] for c, _ in main]; fn = [M[c]["fn"] for c, _ in main]
y = range(len(main))
b.barh(y, tp, color=C["tp"], label="correct reports (TP)")
b.barh(y, fp, left=tp, color=C["fp"], label="false alarms (FP)")
b.barh(y, [-v for v in fn], color=C["fn"], label="missed bugs (FN)")
for i in y:
    b.text(tp[i] + fp[i] + 3, i, f"{tp[i]} correct, {fp[i]} false, {fn[i]} missed", va="center", fontsize=5.5)
b.set_yticks(list(y)); b.set_yticklabels([l.replace("\n", " ") for l in labels], fontsize=6.3); b.invert_yaxis()
b.axvline(0, color="black", linewidth=0.6)
b.set_xlim(-20, 265); b.set_xlabel("number of bugs", fontsize=6.3)
b.spines[["top", "right"]].set_visible(False)
b.legend(frameon=False, fontsize=5.8, loc="upper center", bbox_to_anchor=(0.45, -0.22), ncol=3)
b.set_title("(b) Reports and missed bugs (33 ground-truth bugs)", fontsize=7.5, loc="left", pad=14)
plt.tight_layout(pad=0.4, w_pad=1.5)
fig.savefig(os.path.join(OUT, "results.pdf")); fig.savefig(os.path.join(OUT, "results.png"), dpi=200)

# ---- Figure: extensions
ext = [("M3", "M2\nLLM only"), ("M3c", "M2+\nLLM +\nchecklist"), ("M4", "M3\nhybrid"), ("M4s4", "M3-4w\nM3 rules,\n4 widths only"), ("M4nr", "M3-nr\nno double-\ncheck")]
fig, ax = plt.subplots(figsize=(3.4, 2.2))
bars(ax, ext)
ax.set_xticklabels([l for _, l in ext], fontsize=6)
ax.legend(ncol=3, frameon=False, loc="upper left", bbox_to_anchor=(0, 1.15), fontsize=6.3)
plt.tight_layout(pad=0.3)
fig.savefig(os.path.join(OUT, "extensions.pdf")); fig.savefig(os.path.join(OUT, "extensions.png"), dpi=200)
print("wrote report/figs/results.pdf and extensions.pdf")

# ---- Figure: generic vs. LLM-written rules (kinds and overlap with the ground-truth rules)
import sys as _sys
_sys.path.insert(0, ROOT)
from collections import Counter
from method import vizassert_compile as vc
split = json.load(open(os.path.join(ROOT, "configs", "split.json")))
KINDS = ["non_overlap", "contained", "in_viewport", "above", "left_of", "same_row", "equal_width"]
KC = ["#4C78A8", "#E45756", "#F58518", "#72B7B2", "#54A24B", "#B279A2", "#9D755D"]
rows = []
for label, code in [("M1 generic rules", "M1"), ("M3 LLM-written rules", "M4"), ("ground-truth rules", None)]:
    kinds, n, match = Counter(), 0, 0
    for pid in split["test"]:
        gold = json.load(open(os.path.join(ROOT, "data", "gold_assertions", f"{pid}.json")))
        gkeys = {vc.canonical({**g, "page_id": None}) for g in gold}
        rels = gold if code is None else [r for r in json.load(open(os.path.join(ROOT, "results", code, pid, "assertions.json"))) if "revised_from" not in r]
        for r in rels:
            kinds[r["type"]] += 1; n += 1; match += vc.canonical({**r, "page_id": None}) in gkeys
    rows.append((label, kinds, n, match))
json.dump([{"set": l, "rules": n, "kinds": dict(k), "match_ground_truth": m} for l, k, n, m in rows],
          open(os.path.join(ROOT, "results", "tables", "rule_compare.json"), "w"), indent=1)
fig, ax = plt.subplots(figsize=(3.4, 1.75))
for i, (label, kinds, n, match) in enumerate(rows):
    left = 0
    for k, col in zip(KINDS, KC):
        v = kinds.get(k, 0)
        ax.barh(i, v, left=left, color=col, edgecolor="white", linewidth=0.3, label=k if i == 0 or kinds.get(k) else None)
        left += v
    txt = f"{n} rules" + ("" if label.startswith("ground") else f"\n{100 * match / n:.0f}% match a true rule")
    if left > 600:
        ax.text(left - 12, i, txt, va="center", ha="right", fontsize=5.4, linespacing=1.0, color="white", fontweight="bold")
    else:
        ax.text(left + 10, i, txt, va="center", fontsize=5.4, linespacing=1.0)
ax.set_yticks(range(len(rows))); ax.set_yticklabels([r[0] for r in rows], fontsize=6.2); ax.invert_yaxis()
ax.set_xlim(0, 800); ax.set_xlabel("number of rules on the 6 test pages", fontsize=6.2)
ax.spines[["top", "right"]].set_visible(False)
h = [plt.Rectangle((0, 0), 1, 1, color=c) for c in KC]
ax.legend(h, KINDS, ncol=4, frameon=False, fontsize=5.2, loc="upper center", bbox_to_anchor=(0.42, -0.30), handlelength=1.0, columnspacing=0.8)
plt.tight_layout(pad=0.3)
fig.savefig(os.path.join(OUT, "rules.pdf")); fig.savefig(os.path.join(OUT, "rules.png"), dpi=200)
print("wrote report/figs/rules.pdf")
