<!-- Cost summed over pages (from results/<M>/<page>/cost.json); Seq. time = sum of per-call solver + LLM seconds (sequential-equivalent; elapsed time is lower with parallelism) -->
| Method | Pages | Seq. time (min) | Seq./page (s) | Solver calls | Solver (min) | LLM calls | In tok (k) | Out tok (k) |
|:---|---:|---:|---:|---:|---:|---:|---:|---:|
| M1 | 2 | 250.1 | 7502 | 296 | 250.1 | 0 | 0.0 | 0.0 |
| M2 | 2 | 76.7 | 2302 | 95 | 76.7 | 0 | 0.0 | 0.0 |
| M3 | 2 | 0.5 | 15 | 0 | 0.0 | 2 | 24.3 | 2.6 |
| M4 | 2 | 75.3 | 2258 | 80 | 74.0 | 18 | 85.0 | 6.6 |
| M4nr | 2 | 74.4 | 2233 | 80 | 74.0 | 2 | 15.6 | 3.5 |
| M3c | 2 | 0.4 | 11 | 0 | 0.0 | 2 | 24.7 | 1.7 |
| M4s4 | 2 | 0.0 | 0 | 0 | 0.0 | 0 | 0.0 | 0.0 |
