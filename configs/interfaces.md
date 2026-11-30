# Shared interfaces (FROZEN at 2026-11-30 02:46 SGT)

All workstreams read/write these formats. Paths are relative to the repo root. JSON files are UTF-8, 1 object per file unless noted.

## 1. Pages and IDs

- Reference screenshots: Design2Code (SALT-NLP/Design2Code on HuggingFace, ODC-BY). `data/reference/<d2c_id>.png` = top 1600 px of the original 1280-px-wide screenshot.
- Generated page id: `p<d2c_id>_v<k>` (e.g. `p10582_v1`), k = generation variant (1 or 2). Directory `data/pages/<page_id>/`:
  - `page.html` — the final page (only present if preflight passed), `<page_id>.html` + `<page_id>.rkt` (Cassius capture, problem name = `<page_id>`),
  - `attempt<N>.html`, `preflight.json` (list of per-attempt records `{page, attempt, stage: css_scan|capture|accept, ok, errors?, tokens}`).
- Split: `configs/split.json` = `{"dev": [page_id,...], "test": [page_id,...], "categories": {page_id: "sidebar"|"grid"|"nav-columns"}}`. One variant per reference in the split. Dev = references 10582 and 9656 (fixed before any results).

## 2. Elements

Every layout element in a generated page has a unique `id` (enforced by `prompts/generate.md`). **Elements are referred to by their id string everywhere** (assertions, oracle, bug reports). The DOM summary `data/pages/<page_id>/dom.json` (written by the oracle workstream) = list of `{id, tag, parent_id (nearest ancestor with an id, or null), display, float, position, box_1280: [l,t,r,b]}` in document order.

## 3. Relation (assertion) vocabulary

7 relation kinds over element ids (the plan's "left-of / above ordering" type is split into two kinds). Tolerance `TOL = 1` px everywhere (oracle and VizAssert compile identically). Boxes are **border boxes**; `L,T,R,B` = left, top, right, bottom in page coordinates; `VW` = layout viewport width (root block width).

| type | elements | holds iff | width range |
|---|---|---|---|
| `non_overlap` | [A, B] (unordered) | `R_A ≤ L_B+TOL ∨ R_B ≤ L_A+TOL ∨ B_A ≤ T_B+TOL ∨ B_B ≤ T_A+TOL` (separating axis, P5) | 320–1920 |
| `contained` | [A, P] (A inside P) | `L_A ≥ L_P−TOL ∧ T_A ≥ T_P−TOL ∧ R_A ≤ R_P+TOL ∧ B_A ≤ B_P+TOL` | 320–1920 |
| `in_viewport` | [A] | `L_A ≥ −TOL ∧ R_A ≤ VW+TOL` (no horizontal overflow) | 320–1920 |
| `above` | [A, B] (ordered) | `B_A ≤ T_B+TOL` | 320–1920 |
| `left_of` | [A, B] (ordered) | `R_A ≤ L_B+TOL` | 1024–1920 |
| `same_row` | [A, B] (unordered) | `T_A < B_B−TOL ∧ T_B < B_A−TOL` (vertical extents overlap) | 1024–1920 |
| `equal_width` | [A, B] (unordered) | `|(R_A−L_A) − (R_B−L_B)| ≤ TOL` | 1024–1920 |

Rationale for the two ranges: safety relations (overlap, containment, overflow, vertical order) must hold at every width; arrangement relations (side-by-side, same row, equal columns) encode the *desktop* design of the reference screenshot and are checked over VizAssert's own default desktop range 1024–1920.

Assertion JSON (`*.assertions.json` = list):
```json
{"id": "p10582_v1:M4:003", "page_id": "p10582_v1", "type": "non_overlap", "elements": ["sidebar", "main"],
 "source": "M1|M2|M4|M4nr|gold", "rationale": "free text (optional)"}
```
Canonical key for matching: `(page_id, type, elements)` with `elements` sorted for unordered types (`non_overlap`, `same_row`, `equal_width`).
The VizAssert rendering of an assertion is produced only by `method/vizassert_compile.py::compile(assertion) -> (test_name, text)`.

## 4. Verifier output (one per assertion), `results/<method>/<page_id>/verify.jsonl`
```json
{"assertion_id": "...", "result": "holds|cex|error|timeout", "cex_width": 412.3, "seconds": 3.1, "range": [320, 1920]}
```
`cex_width` = width of the root `<html>` block in the counterexample (layout viewport width). CLI: `python baseline/verify.py <page_id> <assertions.json> --out <verify.jsonl> [-j N]`.

## 5. Oracle

- Rendering: Firefox (same ESR as capture) via Selenium; page loaded **inside an `<iframe>` whose width is the target width** (P9: headless window cannot go below 500 px); iframe height 3000 px, no scrollbars.
- Widths: 320, 328, …, 1920 (step 8; 201 widths). Width = iframe content width = layout viewport width `VW`.
- Output `data/oracle/<page_id>.json`:
```json
{"page_id": "...", "widths": [320, ...], "vw": {"320": 320, ...},
 "boxes": {"<elem_id>": {"320": [l, t, r, b], ...}, ...}}
```
- `scripts/oracle_check.py`: `check(relation_dict, oracle) -> list of violating width intervals [[lo, hi], ...]` (over the relation's type range, consecutive violating sample widths merged). Also renders screenshots: `scripts/render.py <page_id> <width> <out.png>` (iframe trick, full page height up to 3000 px).

## 6. Gold relations and ground truth

- `data/gold_assertions/<page_id>.json` = list of assertion objects with `source: "gold"`, written from the **reference screenshot** (design intent), labelled `"drafted_by": "agent"`.
- Ground-truth bugs `data/ground_truth/<page_id>.json` = gold relations whose oracle `check` is non-empty, each with `"widths": [[lo,hi],...]`.

## 7. Bug reports (all methods), `results/<method>/<page_id>/bugs.json` = list
```json
{"page_id": "...", "type": "non_overlap", "elements": ["a", "b"], "widths": [lo, hi], "method": "M1|M2|M3|M4|M4nr",
 "evidence": "cex at 412.3px / LLM explanation / ...", "assertion_id": "..."}
```
For VizAssert-based methods `widths = [w, w]` with w the counterexample width.

## 8. Matching rule (evaluation)

A reported bug matches a ground-truth bug iff same `page_id`, same `type`, same canonical element tuple, and the reported width interval intersects one of the GT intervals after widening both by ±16 px (two oracle steps; the scrollbar is already subtracted from the counterexample width, D5). Each GT bug is matched at most once; duplicates of an already-matched report count neither as TP nor FP (they are reported separately). Precision = TP / (#reports), Recall = TP / (#GT bugs), F1. A second, assertion-free precision ("oracle-confirmed") counts a report as correct if the oracle shows the reported relation violated anywhere in its range.

## 9. Cost accounting, `results/<method>/<page_id>/cost.json`
```json
{"method": "M4", "page_id": "...", "wall_seconds": 812.3, "solver_calls": 41, "solver_seconds": 233.0,
 "llm_calls": 7, "input_tokens": 52311, "output_tokens": 8123,
 "extra": {"assertions_initial": 14, "refine_rounds": 2, "revised": 3, "dropped": 2, "confirmed_bugs": 4}}
```
`extra` is free-form per method. Methods without LLM put 0 for LLM fields; M3 has 0 solver calls.

## 10. Method output directories
`results/{M1,M2,M3,M4,M4nr}/<page_id>/` contains `assertions.json` (not M3), `verify.jsonl` (not M3), `bugs.json`, `cost.json`, and for LLM methods `trace.json` (all prompts' cache keys + parsed responses, for case studies).
