**Progress: 267/356 runs** (89 tasks × 4 conditions × 1 models)

| model | condition | runs | T1 | T2 | T3 | T4 | T5 | avg_acc | fully | s/turn | calls/turn | in/turn | out/turn | max_in | edit_fail | hit_limit | compacted | model_err |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| qwen3-coder:30b | plain | 89 | 21.3% | 39.3% | 30.3% | 43.5% | 48.0% | 36.5% | 2.2% | 9 | 1.0 | 2901 | 335 | 12056 | – | 0.0% | 0.0% | 0 |
| qwen3-coder:30b | cc_full | 89 | 31.5% | 24.7% | 28.1% | 38.8% | 44.0% | 33.4% | 2.2% | 67 | 8.5 | 147782 | 1835 | 51749 | 27.6% | 10.9% | 0.0% | 0 |
| qwen3-coder:30b | cc_nobash | 89 | 30.3% | 22.5% | 23.6% | 32.9% | 28.0% | 27.5% | 4.5% | 28 | 4.3 | 48606 | 884 | 46791 | 26.2% | 1.1% | 0.0% | 0 |
| qwen3-coder:30b | cc_write | – | – | – | – | – | – | – | – | – | – | – | – | – | – | – | – | – |
