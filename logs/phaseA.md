# Phase A — environment rebuild and baseline validation (2026-11-30 02:23–03:05 SGT)

Host: Ubuntu 24.04 VM, 24 cores, 216 GB RAM (no Windows/WSL layer needed).

| Component | Version | How |
|---|---|---|
| Z3 | 4.8.8 (official GitHub release binary, z3-4.8.8-x64-ubuntu-16.04.zip) | `env/setup.sh` → `env/bin/z3` (P1: never apt's 4.8.12) |
| Racket | 8.10 CS, full distribution (Ubuntu's `racket` package lacks rackunit and `raco make`) | `env/racket/` |
| Firefox | 128.5.0esr | `env/firefox/` |
| geckodriver | 0.35.0 | `env/bin/` |
| Selenium | 4.54.0 | `env/venv` |
| TypeScript | 5.4.5 (to build `capture/all.js`) | `env/node/` |
| Cassius | commit 60dad9e9b2b4de3b13451ce54cdc1bd55ca64824 (2022-12-24) | `third_party/Cassius` + `baseline/patches/*.patch` |

## Compatibility patches (no analysis logic changed)
1. `01-selenium4-capture.patch` (P2): Selenium 4 removed `Options.headless`, the `firefox_profile=` kwarg and `WebDriver.profile`; headless via `-headless` argument, profile via `options.profile`, `devPixelsPerPx` set before launch.
2. `02-z3-model-parse.patch` (P3): Z3 ≥ 4.8 prints `(model (define-fun …) …)`; Cassius' parser called `first` on the leading `model` symbol (`first: contract violation … given: 'model`). Fix: skip non-list entries.
3. `03-configurable-width-range.patch`: the verification range was hard-coded in `dom-set-range` (w 1024–1920, h 800–1080, fs 16–32). Now overridable via `CASSIUS_RANGE_W/_H/_FS`; defaults unchanged. We use w 320–1920 (or 1024–1920 for arrangement relations), fs 16–16.

## Validation (tiny pages in `baseline/testpages/`, captured with the patched capture.py)
- `accept` on gap/touch/overlap50/sidebar: all "Accepted!" (~2.6 s each).
- P5 separating-axis predicate vs built-in `overlaps` (W 320–1920, fs 16), `baseline/testpages/p5.vizassert`:

| page | separating axis | built-in `(not (overlaps a b))` | truth |
|---|---|---|---|
| touch (A bottom = B top) | Verified | Verified | no overlap |
| overlap50 (B moved up 50 px, position:relative) | **Counterexample** | **Verified (false negative)** | overlap |
| gap (20 px) | Verified | Verified | no overlap |
| sidebar (300 px float + margin-left:40%) | Counterexample @ W≈332 | Counterexample | overlap below ~762 |

  The built-in false *positive* reported by the earlier exploratory session (adjacent siblings) was **not** reproduced here.
- Breakpoint: sidebar non-overlap is Verified for W ∈ [770, 1920], Counterexample for [320, 755] and for [758, 766] (cex at 758.09) — consistent with 0.4·(W − 12 px modelled scrollbar) < 300 ⇔ W < 762.
- Bundled assertion `no-horizontal-scroll` (bench/assertions/assertions.vizassert) on sidebar: Verified.
- Timing: ~2.5–2.8 s per assertion on tiny pages; 10–100 s on generated pages under load.

## Root cause of the `overlaps` false negative (investigated 2026-11-30)
- `overlaps` (Cassius `src/spec/fonts.rkt`) compares `top-outer`/`bottom-outer`/`left-outer`/`right-outer`, i.e. margin edges, and does not add the relative-position offsets `xo`/`yo`. The assertion-language edges `top`/`left`/... (`src/assertions.rkt`) are border edges plus `xo`/`yo`.
- overlap50 (`position: relative; top: -50px`): solver proves `top-outer(B) = 100` (= bottom of A) while `top(B) = 50`; the y-axis half of `overlaps` is proved false, so `not overlaps` is Verified.
- Control page with `margin-top: -50px` instead (accepted by Cassius): built-in again Verified, `top-outer(B) = 100` proved, separating-axis test gives a counterexample. A negative margin moves the border box but not the margin edge.
