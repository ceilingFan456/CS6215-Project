<!-- Cost summed over pages (from results/<M>/<page>/cost.json); Seq. time = sum of per-call solver + LLM seconds (sequential-equivalent; elapsed time is lower with parallelism) -->
| Method | Pages | Seq. time (min) | Seq./page (s) | Solver calls | Solver (min) | LLM calls | In tok (k) | Out tok (k) |
|:---|---:|---:|---:|---:|---:|---:|---:|---:|
| M1 | 2 | 4.0 | 120 | 12 | 3.0 | 0 | 0.0 | 0.0 |
| M2 | 2 | 6.7 | 200 | 24 | 5.7 | 0 | 0.0 | 0.0 |
| M3 | 2 | 1.3 | 40 | 0 | 0.0 | 2 | 18.0 | 1.4 |
| M4 | 2 | 20.0 | 600 | 40 | 13.3 | 10 | 80.0 | 12.0 |
| M4nr | 2 | 10.0 | 300 | 20 | 6.7 | 2 | 24.0 | 4.0 |
