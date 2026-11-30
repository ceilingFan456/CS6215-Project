#!/usr/bin/env bash
# After the human edits review/*.md: apply the review, recompute ground truth, re-run M2 (solver, cached where
# unchanged), re-evaluate all methods and redraw figures. M1/M3/M4 outputs do not depend on gold and are reused.
set -euo pipefail
cd "$(dirname "$0")/.."
PY=env/venv/bin/python
$PY scripts/apply_review.py
$PY scripts/oracle_check.py --ground-truth --all
$PY baseline/run_m2.py --split all
for s in test dev all; do $PY scripts/eval.py --split $s; done
$PY scripts/make_figures.py
$PY scripts/eval_fidelity.py
$PY scripts/case_candidates.py
$PY scripts/eval_extra.py
$PY scripts/make_macros.py
$PY scripts/make_report_figs.py
$PY scripts/make_report_tables.py
(cd report && latexmk -pdf -interaction=nonstopmode main.tex >/dev/null && echo "report rebuilt")
echo "NOTE: re-check results/case_studies.md claims that depend on gold (TP/FP/FN status)."
echo "Done. Tables: results/tables/, figures: results/figures/"
