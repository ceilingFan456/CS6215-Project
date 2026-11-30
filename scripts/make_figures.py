#!/usr/bin/env python3
"""Figures for the report (PDF + PNG, sized for a 2-column ACM paper, single column = 3.33 in).

    env/venv/bin/python scripts/make_figures.py [--root DIR] [--split test|dev|all] [--pages P1,P2] [--out DIR]

(a) per_page.{pdf,png}: one small panel per method; per page, stacked TP (up) + FP (up) and FN (down).
(b) timeline.{pdf,png}: "violation timeline" for 1-2 pages: x = window width 320-1920, one row per GT bug with its
    violating width intervals (from the oracle ground truth); markers = counterexample widths reported by M1/M2/M4
    for the same canonical relation (filled = matched the GT bug, hollow = FP/duplicate); dotted vertical lines =
    the four widths M3 looks at. Default pages: the two pages with the most GT bugs (ties: more off-sample bugs).
Uses the matching code of scripts/eval.py, so the numbers agree with results/tables/.
"""
import argparse, importlib.util, os, sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.lines import Line2D  # noqa: E402
from matplotlib.patches import Patch  # noqa: E402

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_spec = importlib.util.spec_from_file_location("eval_mod", os.path.join(REPO, "scripts", "eval.py"))
ev = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(ev)

COL_W = 3.33
C_TP, C_FP, C_FN = "#257de0", "#f47230", "#b4b4b4"
MARK = {"M1": ("o", "#257de0", -0.24), "M2": ("^", "#f47230", 0.0), "M4": ("D", "#00a888", 0.24)}
plt.rcParams.update({"font.size": 7, "axes.titlesize": 7, "axes.labelsize": 7, "xtick.labelsize": 6,
                     "ytick.labelsize": 6, "legend.fontsize": 6, "pdf.fonttype": 42, "ps.fonttype": 42,
                     "axes.spines.top": False, "axes.spines.right": False, "axes.linewidth": 0.6,
                     "xtick.major.width": 0.6, "ytick.major.width": 0.6, "font.family": "DejaVu Sans"})


def save(fig, out_dir, name):
    os.makedirs(out_dir, exist_ok=True)
    for ext in ("pdf", "png"):
        fig.savefig(os.path.join(out_dir, "%s.%s" % (name, ext)), bbox_inches="tight", dpi=300)
    plt.close(fig)
    print("wrote", os.path.join(out_dir, name + ".{pdf,png}"))


def short_pid(pid):
    return pid[1:] if pid.startswith("p") else pid


def fig_per_page(M, out_dir):
    ms, pages = M["config"]["methods"], M["config"]["pages"]
    if not ms or not pages:
        print("[figures] per_page: nothing to plot")
        return
    top = max([M["pages"][p][m]["tp"] + M["pages"][p][m]["fp"] for p in pages for m in ms] + [1])
    bot = max([M["pages"][p][m]["fn"] for p in pages for m in ms] + [1])
    fig, axes = plt.subplots(len(ms), 1, figsize=(COL_W, 0.62 * len(ms) + 0.5), sharex=True, sharey=True)
    axes = axes if len(ms) > 1 else [axes]
    x = list(range(len(pages)))
    for ax, m in zip(axes, ms):
        tp = [M["pages"][p][m]["tp"] for p in pages]
        fp = [M["pages"][p][m]["fp"] for p in pages]
        fn = [M["pages"][p][m]["fn"] for p in pages]
        ax.bar(x, tp, 0.6, color=C_TP, edgecolor="white", linewidth=0.5)
        ax.bar(x, fp, 0.6, bottom=tp, color=C_FP, edgecolor="white", linewidth=0.5)
        ax.bar(x, [-v for v in fn], 0.6, color=C_FN, edgecolor="#555555", linewidth=0.4, hatch="////")
        ax.axhline(0, color="#333333", linewidth=0.6)
        ax.set_ylim(-bot - 0.5, top + 0.5)
        ax.text(1.0, 0.98, m, transform=ax.transAxes, ha="right", va="top", fontweight="bold")
        ax.yaxis.set_major_locator(matplotlib.ticker.MaxNLocator(3, integer=True))
        ax.yaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda v, _: "%d" % abs(v)))
        ax.grid(axis="y", color="#e6e6e6", linewidth=0.4)
        ax.set_axisbelow(True)
    axes[-1].set_xticks(x)
    axes[-1].set_xticklabels([short_pid(p) for p in pages], rotation=35, ha="right")
    axes[-1].set_xlabel("page")
    fig.text(0.0, 0.5, "bugs (FN below axis)", rotation=90, va="center", ha="left")
    axes[0].legend(handles=[Patch(color=C_TP, label="TP"), Patch(color=C_FP, label="FP"),
                            Patch(facecolor=C_FN, edgecolor="#555555", hatch="////", label="FN")],
                   ncol=3, loc="lower left", bbox_to_anchor=(0.0, 1.02), frameon=False, handlelength=1.2)
    fig.subplots_adjust(hspace=0.15, left=0.12)
    save(fig, out_dir, "per_page")


def pick_pages(M, n=2):
    cnt = {}
    for g in M["gt_bugs"]:
        a, b = cnt.get(g["page_id"], (0, 0))
        cnt[g["page_id"]] = (a + 1, b + g["off_sample"])
    return [p for p, _ in sorted(cnt.items(), key=lambda kv: (-kv[1][0], -kv[1][1], kv[0]))[:n]]


def label(g):
    t = g["type"]  # keep the relation-kind spelling used in the paper (in_viewport, ...)
    s = "%s(%s)" % (t, ", ".join(g["elements"]))
    return s if len(s) <= 34 else s[:32] + "..)"


def fig_timeline(M, root, results, gt_dir, pages, out_dir):
    gts = {p: ev._load(os.path.join(gt_dir, p + ".json"), []) for p in pages}
    pages = [p for p in pages if gts[p]]
    if not pages:
        print("[figures] timeline: no page with GT bugs")
        return
    rows = [len(gts[p]) for p in pages]
    fig, axes = plt.subplots(len(pages), 1, figsize=(COL_W, 0.24 * sum(rows) + 0.75 * len(pages) + 0.3),
                             sharex=True, gridspec_kw={"height_ratios": [r + 1.2 for r in rows]})
    axes = axes if len(pages) > 1 else [axes]
    for ax, pid in zip(axes, pages):
        gt = gts[pid]
        reps = {m: [r for r in ev.load_method(results, m, pid)["bugs"] if (r.get("page_id") or pid) == pid]
                for m in MARK}
        status = {m: ev.match_page(gt, reps[m], pid)["status"] for m in MARK}
        for w in ev.SAMPLED:
            ax.axvline(w, color="#555555", linestyle=":", linewidth=0.7, zorder=1)
        for i, g in enumerate(gt):
            y = len(gt) - 1 - i
            lo_rng = ev.RANGE.get(g["type"], ev.FULL)[0]
            if lo_rng > 320:
                ax.barh(y, lo_rng - 320, left=320, height=0.8, color="#f2f2f2", edgecolor="none", zorder=0)
            for lo, hi in ev.intervals(g.get("widths"), g["type"]):
                ax.barh(y, max(hi - lo, 0) + ev.STEP, left=lo - ev.STEP / 2, height=0.42, color="#8c8c8c",
                        edgecolor="none", zorder=2)
            key = ev.canonical(g, pid)
            for m, (mk, col, dy) in MARK.items():
                for r, st in zip(reps[m], status[m]):
                    if ev.canonical(r, pid) != key:
                        continue
                    hit = st == "TP" and ev.report_matches(r, g, pid)
                    for lo, hi in ev.intervals(r.get("widths"), r.get("type")):
                        ax.plot([(lo + hi) / 2], [y + dy], marker=mk, markersize=3.6, linestyle="none",
                                markerfacecolor=col if hit else "white", markeredgecolor=col,
                                markeredgewidth=0.8, zorder=3)
        ax.set_yticks(range(len(gt)))
        ax.set_yticklabels([label(g) for g in reversed(gt)], fontsize=5.5)
        ax.set_ylim(-0.6, len(gt) - 0.4)
        ax.set_xlim(300, 1940)
        ax.set_title(pid, loc="left", fontsize=6.5, pad=2)
        ax.tick_params(axis="y", length=0)
    axes[-1].set_xticks([320, 768, 1024, 1280, 1600, 1920])
    axes[-1].set_xlabel("window width (px)")
    handles = [Patch(color="#8c8c8c", label="broken in Firefox"),
               Line2D([], [], color="#555555", linestyle=":", linewidth=0.7, label="widths M3 sees")]
    handles += [Line2D([], [], marker=mk, color=col, linestyle="none", markersize=3.6, label=m + " counterexample")
                for m, (mk, col, _) in MARK.items()]
    handles += [Line2D([], [], marker="^", markerfacecolor="white", color="#555555", linestyle="none", markersize=3.6,
                       label="hollow = not a match")]
    axes[0].legend(handles=handles, ncol=3, loc="lower left", bbox_to_anchor=(0.0, 1.08), frameon=False,
                   handlelength=1.4, columnspacing=1.0)
    fig.subplots_adjust(hspace=0.35)
    save(fig, out_dir, "timeline")


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--root", default=REPO)
    ap.add_argument("--split", default="test", choices=["test", "dev", "all"])
    ap.add_argument("--results", default="results")
    ap.add_argument("--gt", default="data/ground_truth")
    ap.add_argument("--oracle", default="data/oracle")
    ap.add_argument("--pages", default=None, help="comma-separated page ids for the timeline figure")
    ap.add_argument("--out", default=None, help="output dir (default <root>/results/figures)")
    a = ap.parse_args()
    root = os.path.abspath(a.root)
    M = ev.evaluate(root, a.split, a.results, a.gt, a.oracle)
    out = ev.resolve(root, a.out or os.path.join("results", "figures"))
    fig_per_page(M, out)
    pages = a.pages.split(",") if a.pages else pick_pages(M)
    fig_timeline(M, root, ev.resolve(root, a.results), ev.resolve(root, a.gt), pages, out)


if __name__ == "__main__":
    sys.exit(main())
