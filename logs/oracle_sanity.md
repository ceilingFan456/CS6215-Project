# Oracle P9 sanity check (iframe vs real window)

Date: 2026-11-29. Firefox ESR 128.5 headless, geckodriver 0.35, Selenium 4 (env/venv).

Question: does the iframe trick (page loaded in a `scrolling="no"` iframe of width W, height 3000 px;
VW = iframe `documentElement.clientWidth`) give the same border boxes as rendering the page in a real
top-level window whose `documentElement.clientWidth` equals W? Only widths >= 600 are comparable, because
headless Firefox floors the *window* width (observed: requested 400 px window -> innerWidth 450,
clientWidth 438), which is exactly why the oracle uses the iframe (P9).

Method (`scripts/oracle_selftest.py --sanity`): for each page compute the full 201-width oracle via the
iframe; then for W in 640, 800, 1024, 1280, 1920 load the page top-level, resize the window iteratively
until `documentElement.clientWidth == W` and `innerHeight == 3000` (so `vh` matches the iframe), read
`getBoundingClientRect()+scroll` of every id'd element and take the max abs coordinate difference.

Command:
```
env/venv/bin/python scripts/oracle_selftest.py --sanity baseline/testpages/sidebar.html baseline/testpages/overlap50.html p10582_v1 p9656_v1
```

## Result

| page | max abs diff over 5 widths, all id'd elements |
|---|---|
| p10582_v1 (41 elements) | 0.003 px (= oracle's 2-decimal rounding; sub-pixel text widths) |
| p9656_v1 (55 elements) | 0.000 px |
| baseline/testpages/sidebar.html | 0.000 px |
| baseline/testpages/overlap50.html | 0.000 px |

Conclusion: the iframe oracle is identical to real-window rendering (up to the 0.005 px rounding of stored
coordinates) at all compared widths. Note: the two real pages contain no `@media` rules; in-place iframe
resizing with media queries is covered separately by the self-test (sweep == fresh load at 7 widths,
including both sides of two breakpoints).

## Raw output and timings

```
baseline/testpages/sidebar.html: oracle sweep (201 widths) 0.27s; max |iframe - window| = 0.000 px (at (1024, 'main'))
baseline/testpages/overlap50.html: oracle sweep (201 widths) 0.09s; max |iframe - window| = 0.000 px (at (1920, None))
p10582_v1: oracle sweep (201 widths) 0.34s; max |iframe - window| = 0.003 px (at (1920, 'nav-item-1'))
p9656_v1: oracle sweep (201 widths) 0.51s; max |iframe - window| = 0.000 px (at (1920, None))

| page | width | real clientWidth | real innerHeight | #boxes | max abs diff (px) | worst id | real-window s |
|---|---|---|---|---|---|---|---|
| baseline/testpages/sidebar.html | 640 | 640 | 3000 | 2 | 0.000 | - | 0.14 |
| baseline/testpages/sidebar.html | 800 | 800 | 3000 | 2 | 0.000 | - | 0.12 |
| baseline/testpages/sidebar.html | 1024 | 1024 | 3000 | 2 | 0.000 | main | 0.05 |
| baseline/testpages/sidebar.html | 1280 | 1280 | 3000 | 2 | 0.000 | - | 0.10 |
| baseline/testpages/sidebar.html | 1920 | 1920 | 3000 | 2 | 0.000 | - | 0.07 |
| baseline/testpages/overlap50.html | 640 | 640 | 3000 | 2 | 0.000 | - | 0.10 |
| baseline/testpages/overlap50.html | 800 | 800 | 3000 | 2 | 0.000 | - | 0.06 |
| baseline/testpages/overlap50.html | 1024 | 1024 | 3000 | 2 | 0.000 | - | 0.05 |
| baseline/testpages/overlap50.html | 1280 | 1280 | 3000 | 2 | 0.000 | - | 0.06 |
| baseline/testpages/overlap50.html | 1920 | 1920 | 3000 | 2 | 0.000 | - | 0.05 |
| p10582_v1 | 640 | 640 | 3000 | 41 | 0.003 | nav-item-1 | 0.08 |
| p10582_v1 | 800 | 800 | 3000 | 41 | 0.003 | nav-item-1 | 0.09 |
| p10582_v1 | 1024 | 1024 | 3000 | 41 | 0.003 | nav-item-1 | 0.06 |
| p10582_v1 | 1280 | 1280 | 3000 | 41 | 0.003 | nav-item-1 | 0.07 |
| p10582_v1 | 1920 | 1920 | 3000 | 41 | 0.003 | nav-item-1 | 0.10 |
| p9656_v1 | 640 | 640 | 3000 | 55 | 0.000 | - | 0.12 |
| p9656_v1 | 800 | 800 | 3000 | 55 | 0.000 | - | 0.10 |
| p9656_v1 | 1024 | 1024 | 3000 | 55 | 0.000 | - | 0.07 |
| p9656_v1 | 1280 | 1280 | 3000 | 55 | 0.000 | - | 0.06 |
| p9656_v1 | 1920 | 1920 | 3000 | 55 | 0.000 | - | 0.07 |

real	0m7.379s
user	0m6.371s
sys	0m2.475s
```

## Self-test (`env/venv/bin/python scripts/oracle_selftest.py`, ~5 s)

All 11 checks pass, including: `non_overlap(side, main)` on sidebar.html violated on exactly [[320, 744]]
(holds from 752 up; analytic boundary VW = 750), vw == iframe width at all 201 widths (incl. < 500 px),
resize sweep == fresh load (max diff 0.00 px), missing id -> OracleError.

## Oracle timing

`scripts/oracle.py --all -j 4`: 20 pages in 12.2 s wall (0.4-1.4 s per page for 201 widths, incl. browser
load); browser start-up ~3 s per worker.
