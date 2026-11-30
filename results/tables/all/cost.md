<!-- Cost summed over pages (from results/<M>/<page>/cost.json); Seq. time = sum of per-call solver + LLM seconds (sequential-equivalent; elapsed time is lower with parallelism) -->
| Method | Pages | Seq. time (min) | Seq./page (s) | Solver calls | Solver (min) | LLM calls | In tok (k) | Out tok (k) |
|:---|---:|---:|---:|---:|---:|---:|---:|---:|
| M1 | 8 | 1041.9 | 7815 | 1049 | 1041.9 | 0 | 0.0 | 0.0 |
| M2 | 8 | 374.7 | 2810 | 375 | 374.7 | 0 | 0.0 | 0.0 |
| M3 | 8 | 2.2 | 16 | 0 | 0.0 | 8 | 103.9 | 11.6 |
| M4 | 8 | 345.6 | 2592 | 312 | 340.9 | 57 | 290.4 | 24.4 |
| M4nr | 8 | 343.2 | 2574 | 312 | 340.9 | 8 | 63.6 | 15.4 |
| M3c | 8 | 1.8 | 13 | 0 | 0.0 | 8 | 105.5 | 9.3 |
| M4s4 | 8 | 0.0 | 0 | 0 | 0.0 | 0 | 0.0 | 0.0 |
