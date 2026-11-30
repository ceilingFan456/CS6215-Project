<!-- Cost summed over pages (from results/<M>/<page>/cost.json); Seq. time = sum of per-call solver + LLM seconds (sequential-equivalent; elapsed time is lower with parallelism) -->
| Method | Pages | Seq. time (min) | Seq./page (s) | Solver calls | Solver (min) | LLM calls | In tok (k) | Out tok (k) |
|:---|---:|---:|---:|---:|---:|---:|---:|---:|
| M1 | 6 | 791.9 | 7919 | 753 | 791.9 | 0 | 0.0 | 0.0 |
| M2 | 6 | 298.0 | 2980 | 280 | 298.0 | 0 | 0.0 | 0.0 |
| M3 | 6 | 1.7 | 17 | 0 | 0.0 | 6 | 79.6 | 9.0 |
| M4 | 6 | 270.3 | 2703 | 232 | 267.0 | 39 | 205.3 | 17.8 |
| M4nr | 6 | 268.8 | 2688 | 232 | 267.0 | 6 | 48.0 | 11.9 |
| M3c | 6 | 1.4 | 14 | 0 | 0.0 | 6 | 80.8 | 7.6 |
| M4s4 | 6 | 0.0 | 0 | 0 | 0.0 | 0 | 0.0 | 0.0 |
