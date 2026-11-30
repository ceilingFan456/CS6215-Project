# M4 / M3 design iterations (dev pages only: p10582_v1, p9656_v1)

Gold relations used for dev scoring: unreviewed agent drafts (data/gold_assertions/, workflow v1). Dev GT = 6 bugs (all in_viewport).

## v1 (~03:06 SGT) — prompts/history/*.v1.md
- Synthesis: reference + generated page @1280 + DOM summary (ids, parents, Cassius 1280 boxes) -> 40 relations/page (hit the 40 cap on both pages).
- p10582_v1: 2 cex, both judged real_bug; both match GT (in_viewport page, nav). Missed in_viewport(footer): no such assertion.
- p9656_v1: 1 cex (in_viewport content @827px) judged **wrong_assertion**: judge argued "a fixed-width 960px template naturally scrolls horizontally below 960px", and proposed a left_of revision (which then wasn't needed). => 0/3 GT found.
- M3 v1: p10582: 10 reports (all in_viewport), p9656: 0 reports.
- Diagnosis: the judge applied its own notion of "acceptable overflow", contradicting the study's defect definition (the gold guidelines and M3 prompt treat horizontal overflow at any width ≥320 px as a defect); synthesis covered too few in_viewport relations.

## v2 (03:12 SGT) — FROZEN (prompts/FROZEN.sha256)
- Added one shared paragraph `prompts/defect_policy.md` verbatim to the M4 synthesis prompt, the M4 judge prompt and the M3 prompt (same policy for both LLM methods => fair).
- Synthesis guidance: "in_viewport for every top-level section (page wrapper, header, nav bar, main content, footer) and every element with a fixed width".
- Judge: "wrong_assertion" redefined as "does not reflect what the reference shows (wrong elements/kind/order)"; "a violation is not excused merely because fixed widths make it unavoidable".
- Result (dev): M4 15 reports, TP 6, FP 9, R 1.00, P 0.40; one counterexample on p9656 was rejected as **spurious** by witness validation (relation held in the real browser). M3 v2: 14 reports, TP 4, R 0.67, P 0.29.
- No further tuning; test pages run once with v2.

## v3 (03:17 SGT) — witness-validation bug fix (code, not prompts); FROZEN for test
- Found on dev p9656_v1: VizAssert cex for `contained(logo, header-wrap)` at layout width 444.7 px (logo right edge 446 > 444.7 + 1).
  Witness validation rendered at round(444.7) = 445 px, where 446 ≤ 445 + 1 (TOL) holds, so the counterexample was
  classified **spurious** and dropped — but the oracle shows the relation violated on [320, 440] px (corrected from 448 after the paper review): a real bug wrongly dropped.
- Fix: validate at floor(w) and ceil(w); the witness is confirmed if the relation is violated at either. Judge prompt now
  states the integer witness width actually rendered.
- Result (dev): M4 16 reports, TP 6, FP 10, R 1.00, P 0.38 (the formerly "spurious" report is a true violation absent from the gold list).
- A partially executed test run with v2 code (started 03:12, aborted 03:16 before any test result was inspected) is archived in
  `archive/aborted_runs/M4_test_v2/`; test pages are run once with v3.
- Found on TEST p14268_v1 (not acted upon, to avoid tuning on test): a spurious counterexample (cex 849.8 px; formal model places nav-item-4 at y 31–49 vs browser 16–34) masked the real violation of contained(nav-item-4, topbar) on [320,472]; M4 dropped the assertion => GT bug missed. A range-splitting refinement (re-verify [320,floor(w)-1] and [ceil(w)+1,1920] after a spurious witness) would address it; reported as limitation/future work only.
