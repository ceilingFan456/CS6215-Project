# CS6215 Project: Testing Coding-Agent-Generated Web Pages

An LLM rebuilds web pages from design screenshots. Such pages often break when the window gets narrower.

![The task](docs/task.png)

*The task. An LLM rebuilt the design (a). The page looks right at 1280 px (b). At 712 px (c), the button is cut off and the links are covered by the image (red boxes leave their blue containers). A correct page adapts (d). A test therefore has to check many window widths, not one screenshot.*

This repo compares three ways to find these layout bugs:

| Name in the report | What it is | Code |
|---|---|---|
| **M1** symbolic | VizAssert (Cassius + Z3) with generic rules | `baseline/run_m1.py` |
| **M2** LLM only | a vision LLM looks at screenshots at 4 widths | `method/m3/run_m3.py` |
| **M3** hybrid (ours) | the LLM writes page-specific rules, VizAssert checks them for all widths, Firefox and the LLM double-check each counterexample | `method/m4/run_m4.py` |
| **M4** reference | VizAssert with the ground-truth rules | `baseline/run_m2.py` |

![The three methods](docs/pipeline.png)

*The three methods. Boxes in the same column do the same kind of work. The bottom row follows one rule through the hybrid on the page above.*

Results on the 6 test pages (33 ground-truth bugs):

![Results](docs/results.png)

The report is `report/main.pdf`. Result folders use the code names (`results/M1`, `results/M3` = report M2, `results/M4` = report M3, `results/M2` = report M4).

## 1. Install (Ubuntu 22.04/24.04, x86_64, about 10 minutes)

```bash
bash env/setup.sh          # downloads Z3 4.8.8, Racket 8.10, Firefox ESR 128, geckodriver, Python deps,
                           # clones Cassius and applies baseline/patches/*.patch
source env/activate.sh     # puts the pinned tools first on PATH (do this in every new shell)
```

Use exactly Z3 4.8.8 (installed by the script). Newer Z3 versions from apt can hang for minutes on the same queries.

## 2. Reproduce every number, table and figure (no API key needed)

```bash
bash scripts/reproduce.sh
```

All LLM answers and solver results are in `cache/`, so this makes no API calls (`LLM_OFFLINE=1` is the default).
It re-runs the browser oracle, all methods, the evaluation, the figures and the report, in about 15-30 minutes.
Outputs: `results/tables/main.md` (main numbers), `report/figs/*.pdf` (report figures), `report/main.pdf`.

## 3. Run the methods yourself

Live LLM calls need credentials (never put them in the repo):

```bash
export ANTHROPIC_API_KEY=...          # provider "anthropic" in configs/llm.yaml (default)
# or: set provider: openai in configs/llm.yaml and export LLM_BASE_URL=... LLM_API_KEY=...
export LLM_OFFLINE=0
```

| Step | Command |
|---|---|
| Generate pages from screenshots (+ Cassius acceptance check) | `env/venv/bin/python method/generate.py p10582_v1 ...` |
| Browser ground truth (Firefox, 201 widths) | `env/venv/bin/python scripts/oracle.py --all` then `scripts/oracle_check.py --ground-truth --all` |
| Symbolic baseline (report M1) | `env/venv/bin/python baseline/run_m1.py --split test` |
| LLM only (report M2) | `env/venv/bin/python method/m3/run_m3.py --split test` |
| Hybrid (report M3) | `env/venv/bin/python method/m4/run_m4.py --split test` |
| Scores | `env/venv/bin/python scripts/eval.py --split test` |
| Review panel used to check the ground truth (Chinese UI; design, element ids and a screenshot at the broken width for each bug) | `env/venv/bin/python scripts/review_server.py`, then open http://localhost:8777 |

`configs/split.json` lists the dev and test pages. Prompts are in `prompts/`.

## 4. What is where

| Path | Contents |
|---|---|
| `baseline/` | VizAssert wrapper, batch verifier, M1/M4 runners, the 3 Cassius compatibility patches |
| `method/` | LLM client, page generation, rule-to-VizAssert compiler, hybrid (`m4/`) and LLM-only (`m3/`) runners |
| `scripts/` | browser oracle, evaluation, figures, `reproduce.sh` |
| `data/` | design screenshots, generated pages, ground-truth rules and bugs, browser measurements |
| `cache/` | every LLM answer and solver result (makes reproduction offline) |
| `results/` | per-method outputs and the tables |
| `report/` | LaTeX sources and `main.pdf` |
| `docs/` | the figures shown in this README (cut from the report) |
| `review/` | the manual review of the ground truth: decisions (`*.state.json`, `*.md`) and the screenshots the review panel shows |
| `archive/gold_before_review/` | the drafted ground-truth rules before the review (the review decisions refer to these rows) |

## TL;DR for coding agents

Paste this to your coding agent:

> Clone this repository and reproduce the CS6215 project results. Work on Linux x86_64.
> 1. Run `bash env/setup.sh`, then `source env/activate.sh`. Do not install Z3 from apt; the script installs Z3 4.8.8, which is required.
> 2. Run `bash scripts/reproduce.sh`. It must finish without new LLM or solver calls (everything comes from `cache/`).
> 3. Check that `results/tables/main.md` shows, on the test split, F1 0.21 for M1, 0.46 for M3, 0.73 for M4 and 0.89 for M2 (code names; in the report these are M1, M2, M3, M4). Report any difference.
> 4. Do not edit anything under `third_party/Cassius` except through `baseline/patches/`, do not change prompts in `prompts/`, and never commit API keys.
> To run the methods on new pages, set an LLM key as in section 3 of the README and follow the command table there.
